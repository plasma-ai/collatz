---
name: math_authoring
desc: |
  Mechanics of authoring pages under wiki/ and docs/ with the wiki CLI:
  name normalization, link forms, generated stubs and views, evidence
  hygiene, formatting conventions, and the update/lint cycle. Complements
  anatomy.md (the law); this page is the tooling how-to, with the
  Collatz-specific rules in their own section.
tags: []
sources: []
created: 2026-07-23T11:43:30Z
updated: 2026-12-25T04:27:04Z
---

# math_authoring

***

Anatomy (`docs/anatomy.md`) is the law of what a claim folder contains; this
page is how the `wiki` CLI behaves while you write one. Consult the relevant
mechanics when retaining mathematics; they are not a checklist to complete
before exploring an idea. Shared provisional work and editable arguments follow
[[anatomy|the research conventions]].

- **Names.** The mathematics wiki's page `name:` is root-relative WITHOUT a
  `wiki/` prefix, and an `_index.md` takes its directory path as its name:
  `theory/<area>/L<id>_<slug>` is the claim index,
  `theory/<area>/L<id>_<slug>/_proof` its proof page. `wiki update --path wiki`
  rewrites nonconforming names -- write them correctly to keep diffs quiet.
- **Wikilinks.** A link to an index page uses the explicit `/_index` form:
  `[[theory/<area>/_index|area chapter]]`,
  `[[theory/<area>/L<id>_<slug>/_index|L<id>]]`. A target that names the
  directory without `/_index` does not resolve, and `wiki lint` fails it; a
  target whose page does not exist is only noted by `wiki lint` (a stale-link
  note), and the repository gate fails on that note. Same-folder non-index pages
  can use plain relative markdown links (`[_proof.md](_proof.md)`).
- **Claim frontmatter.** Wiki fields (name, desc, tags, sources, created,
  updated) PLUS the anatomy fields (id, statement, status, tier, lean,
  depends_on, and the optional standing and assumes) coexist in one block;
  `wiki update` preserves the anatomy fields and re-stamps `updated:` only on a
  page it rewrites; a hand edit leaves the stamp as it was. `tags` and `sources`
  are optional, on a claim card and on every other page: the wiki tool writes
  both empty on a page it creates, and neither `wiki lint` nor the ledger
  requires them. A problem page's `tags` is the one exception ([[anatomy]]
  "Problems and claims").
- **Generated stubs.** `wiki update --path wiki` creates `_index.md` stubs for
  new directories (e.g. `evidence/`) with `desc: ...` placeholders and generates
  the link blocks in every `_index.md`. Fill the stub descs yourself -- lint
  flags them -- and let the link blocks be regenerated, not hand-edited. This
  applies equally to claim evidence and subject-organizing folders in research.
  Reach a particular research approach from a claim through a labeled prose
  link; do not add a generated child row for a page elsewhere.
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
  branch and from parallel contributions). After a move, rewrite
  `<area>/L<id>_<slug>` -> `<area>/<theme>/L<id>_<slug>` across the mathematics
  wiki (match the prefix followed by `/`, `]`, `|`, or `)` to catch all link
  forms), then `wiki update` + `wiki lint` until silent.
- **The claim views are generated -- resolve their merge conflicts by
  regeneration.** `wiki/lemmas.md` and `wiki/standing.md` are rebuilt from claim
  frontmatter by `collatz ledger`; hand edits are overwritten. When parallel
  branches both add claims, a merge may conflict in either file -- never
  hand-merge the rows: resolve the conflict by editing the generated file down
  to either side, then run `collatz ledger` over the merged filesystem and
  commit the regenerated file.
- **Committed conflict markers block `wiki update` -- for everyone.** A merge
  can land literal conflict markers inside a page body (prose markers read as
  authored page text), and once committed they make `wiki update` refuse the
  whole path for every downstream branch that merges the commit. On the error,
  `rg -n '<<<<<<<' -g '*.md'` the tree, resolve by checking the disputed wording
  against the pages it cites (prefer the side whose claims the cited page's
  frontmatter actually supports), and rerun.
- **Batch prose edits: guard the statement fields.** `statement:` frontmatter is
  the audited object of record -- fidelity audits match it clause-for-clause, so
  editorial sweeps (clock-words, dates, citations) must not touch it even when
  the offending phrase sits inside one. After any batch edit, run
  `collatz ledger` and diff `wiki/lemmas.md`: the ledger is generated from
  statements, so an unexpected row change is a statement-field edit to revert.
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
  restriction while authoring.
- **Consequences and evidence prose need the same precision as the statement.**
  A correct core does not justify a false "hence X", a count outside the checked
  window, or an omitted boundary hypothesis. State what the argument proves and
  what remains open. If a correction changes audited mathematics, preserve the
  original subject and explain which warrant applies under [[verification]]; do
  not present the repaired statement as already independently reviewed. Routine
  corrections can proceed without a new independent commission, and qualified
  work can continue while mathematical uncertainty remains visible.
- **Library exposition is written here, not copied.** Restate a source's
  statement with its hypotheses, quantifiers and ranges preserved, and write the
  proof sketch here rather than transcribing the source's proof. Quote at most a
  short attributed phrase where the exact wording matters, and mark it as a
  quotation. Digests and hook sentences follow the same rule; the held PDF and a
  transcription beside it are the only files that carry the source's text.
- **Evidence homes in practice.** Two facts to know when checking the anatomy's
  evidence layout (main.py, util/, assets/, verify/, output/) mechanically:
  `wiki update` generates a legal `_index.md` inside each `evidence/` directory
  (it is a wiki node), and running `main.py` leaves `util/__pycache__/` behind
  -- so gate the layout over tracked files (`git ls-files`), never a filesystem
  walk, or runtime artifacts and the generated index read as violations.
  `wiki update` generates no `_index.md` inside `util/` or `assets/`, which the
  wiki tool does not read, and either folder may hold one tracked `README.md`
  that says what its files are.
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
  `-O`-immune) -- it is also the area convention for `main.py`. Describe the
  mathematical coverage rather than treating an assertion count as evidence
  weight: repeated termination guards can dominate that count.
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
  When a page has stated the need for a byte-identity check, it is done in
  Python -- hashlib over explicit paths, a printed table -- never in an unquoted
  shell loop.
- **A card's How-to-verify must run verbatim in its documented environment.**
  State the working directory. New commands using the shared package normally
  run as `uv run --no-sync python <repo-relative-path>` from the repository
  root; bare `python3` is suitable for a genuinely self-contained driver whose
  environment has been tested. A staged harness that resolves `--python` as a
  cwd-relative Path passes only for absolute venv paths and silently fails bare
  invocation -- resolve interpreter arguments with a `shutil.which` resolver.
- **Frozen checkers are maintained, never re-derived.** A verifier checker
  preserved verbatim under `evidence/verify/` follows the anatomy's verify-leg
  law: maintained, never re-derived -- mechanical maintenance (paths, filenames,
  imports) is legal; the checks themselves are never edited. Preserve the exact
  audited subject and the maintenance history under [[verification]]. Keep that
  diff history trivial to audit: when one frozen module imports a sibling by
  filename (`from l434 import ...`), renaming the sibling forces a matching edit
  inside the frozen file.
- **Stray `__pycache__`.** Running evidence leaves `evidence/__pycache__/`
  behind; the mathematics and library wikis' `.wiki/settings.json` exclude
  patterns cover `**/__pycache__` alongside `util/`, `output/`, and `assets/`,
  so `wiki update` ignores it while the parent folder still holds pages.
  Deleting the dirs (`find wiki library -name __pycache__ -exec rm -rf {} +`)
  keeps trees clean but is hygiene, not a required pre-update step. After a
  source folder is renamed or deleted (`git mv` and `git rm` do not move ignored
  files), a cache left under the old path keeps the retired folder on disk: the
  `**/__pycache__` exclusion covers the cache and not the parent, so
  `wiki update` would mint an `_index.md` for it and its `evidence/` plus a
  subject-index row, and a generator that reads the folder tree refuses or
  miscounts it. In that case delete the whole retired folder before
  `wiki update` or the gate; removing only `__pycache__` leaves empty parents
  that fail the same way.
- **Clear battery/driver residue BEFORE `wiki update`/`wiki lint`.** Update on
  residue ADOPTS untracked junk into tracked link rows. Legal `output/` homes
  are exclude-covered; illegally named output homes (e.g. `final_output/`) are
  not, and a hurried commit sweeps them whole into the lead directory. Evidence
  drivers write only under git-excluded `output/` (or `--outdir`), never in
  place.
- **`git check-ignore` consults the index -- rule-coverage questions pass
  `--no-index`.** A path holding tracked files reports "not ignored" even when a
  rule matches it, so the naive sweep answers "does this hold committed
  content", never "do the rules cover this" (the two readings answer different
  questions).
- **Evidence outputs stay ignored.** Full batteries may write output for many
  claims. Drivers must use ignored `output/`, repository `tmp/`, or an explicit
  external output location. Do not adopt output directories or success logs into
  wiki indexes. If a generated witness or finite data set becomes necessary to
  reproduce a result, retain it deliberately as a documented input under the
  claim's assets; a saved PASS banner is not evidence.
- **A battery log predating a merge is not a gate result** even when the same
  legs ran: it records what the pre-merge bytes printed, not what the merged
  tree prints. Rerun the battery on the merged tree and read the fresh outputs;
  a pre-merge log is a cached artifact, and [[anatomy|the rerun rule]] calls a
  gate that reads one defective.
- **Profile expensive evidence when it may expose avoidable work.** Rebuilding
  the same DFA for each sample can dominate an otherwise cheap computation;
  moving an invariant outside the loop preserves coverage. Use a bounded
  measurement to distinguish such costs from an inherently large search before
  investing in a longer run. A long runtime is not itself evidence of
  mathematical depth.
- **Formatting.** Lint rejects indented equation blocks inside list bullets --
  keep formulas inline in bullets, or lift the equation out of the list. The
  Markdown formatter's hook excludes the problem pages, `wiki/research/`,
  `wiki/theory/` and the generated claim views (the wiki gates own them), so
  mdformat never reflows claim pages at commit -- and never run bare mdformat
  over `wiki/` yourself: it backslash-escapes wikilinks; `wiki update` owns the
  formatting.
- **A list line that is wholly one code span reads as blank.** Lint's
  wrap-mangle pass masks code spans before scanning, so a wrapped continuation
  line consisting entirely of one code span masks to whitespace -- which resets
  the scanner's open-list state, and the NEXT `- ` item is flagged as a "Wrapped
  list marker" (the reported line is the item after the culprit, not the
  culprit). Wrap so every line inside a list item keeps some prose: split a long
  inline tuple list into per-element spans joined by prose commas rather than
  one span broken across lines.
- **Count checks need mathematical meaning.** If the declared grid forces an
  exact count, pin it per mode so a mismatch detects missing or duplicate work.
  An inequality such as `pairs > 100_000` is appropriate only when that bound is
  justified and relevant to the stated check; a guessed threshold adds failure
  modes unrelated to the mathematics.
- **Vary the controlling invariant.** Two checked cells sharing the invariant
  that decides the statement do not test its behavior when that invariant
  changes. Choose additional cases for the distinction they can reveal.
- **A battery green only inside the coincidence locus proves nothing about the
  constants.** A statement's explicit constants can be false while every checked
  profile sits exactly where the wrong and right forms coincide (a parameter at
  0, a dropped factor at 1). Identify the coincidence locus of wrong-vs-right
  and test off it: include cases that can distinguish the competing formulas.
- **Witness pins catch what aggregate counts cannot.** A recount with a
  uniformly shifted base can pass its aggregate checks by coincidence; a named,
  fully-resolved witness row catches the shift immediately. For a census or
  table probe exposed to this failure, retain such a row alongside its aggregate
  checks. Other probes should use controls suited to the property they test.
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
- **Cycle.** After adding or renaming pages: `collatz ledger` when claim
  frontmatter changed, then `wiki update --path wiki`, fix what
  `wiki lint --path wiki` flags, repeat until lint is silent. Run the same cycle
  on the wiki root you touched.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

- **Oxford comma.** In the paper and other prose, put a comma before the final
  conjunction in a list of three or more items. For example, write “the site,
  the date, and the number of odd steps.”
- **Worked names.** The claim index of L24 is
  `theory/spine_potential/L24_windowed_descent_schema`, its proof page is
  `theory/spine_potential/L24_windowed_descent_schema/_proof`, and the explicit
  `/_index` link forms are `[[theory/spine_potential/_index|area chapter]]` and
  `[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]]` for the
  chapter and the claim.
- **The gate is `collatz gate`.** Each of its wiki legs reads `wiki lint --json`
  and fails on the stale-link note the shared text names.
- **Decimal displays: fix the direction AND the marker.** `collatz display-gate`
  classifies every parsed rational display by exact arithmetic; ROUND-UP always
  offends, and ROUND-DOWN offends too unless the display carries an ellipsis or
  truncation marker (`0.403...`). So "fixing" a rounded-up display by rounding
  it down without adding the marker keeps the gate red, and counting ROUND-UP
  lines undercounts offenses. Check a proposed fix against the parser directly
  (`tools.core.display_extinction.scan_text('x.md', text)` -- read
  `hit.offending`) before recording or reporting it. The gate reads an ellipsis
  only as three dots or the single character `…` directly after the digits, and
  a truncation marker only as the words `(truncated)`, `truncated to` or
  `lower bound` after the display: the LaTeX commands `\ldots` and `\dots` do
  not count, so write `0.403...` inside mathematics too.
- **A blank line inside a list item ends the list for lint.** The wrapped-marker
  check counts a list as open only since the last blank line. When an item holds
  a second paragraph or a displayed formula after a blank line, the next `- `
  item written directly under that paragraph is reported as a "Wrapped list
  marker". Put a blank line before the next item.
- **What a claim page may link under Depends on.** The problem claims check
  accepts, in a claim page's **Depends on.** paragraph, a wikilink to a page of
  the mathematics wiki or to a library result page. It refuses a link to a
  library card, the `_index` of a source folder ("name the result page"), and a
  link to a folder without `/_index`.
- **Older drivers writing outside `output/`.** Some older evidence drivers here
  still default to a folder beside themselves (for example `aggregate_output/`,
  `instrument_output/` or `out/`); each moves under its owner's `output/` when
  its claim is next edited, and until then run it with an explicit output folder
  under the owner's `output/` and clear its residue before `wiki update`.

### Filing a claim

The steps below file one new claim. [[anatomy]] "Claims" states what each part
of a claim folder must hold; this list gives the order and the commands, which
run from the repository root.

1. **Find the ID.** The next free ID is one more than the highest in the ledger;
   [[anatomy]] "Claims" states the rule and how a reserved block is asked for.
   `grep -o '^| L[0-9]* ' wiki/lemmas.md | tr -dc '0-9\n' | sort -n | tail -n 1`
   prints the highest number.
2. **Make the folder.** It is `wiki/theory/<area>/L<id>_<slug>/`, in the area or
   in one of its organizing subtrees, with a slug of lowercase words joined by
   underscores. A recent claim folder holds four files: the card `_index.md`,
   the proof page `_proof.md`, the program `evidence/main.py` and its page
   `evidence/_index.md`. A claim whose proof is a research route has no
   `_proof.md`: its card links the route's pages, and the evidence stays with
   the route.
3. **Write the card.** The front matter of `_index.md` carries, in this order,
   `name` (the folder's path from the wiki root, `theory/<area>/L<id>_<slug>`),
   `desc`, `tags`, `sources`, `id`, `statement`, `status`, `tier`, `depends_on`,
   `created` and `updated`; `assumes` and `lean`, when the claim has them, sit
   between `tier` and `depends_on`. [[anatomy]] "Claims" states what `id`,
   `statement`, `status`, `tier`, `lean`, `depends_on` and the optional keys
   hold. `desc` says what the claim gives and what it does not, since the area
   index repeats it; lint notes a `desc` past 500 characters. `statement` is the
   exact claim, whole, with its conventions; recent statements end with a tag
   that names the map, such as `[map: shortcut T]`. A proof recorded by its
   author is `status: proved` with `tier: 0`. `depends_on` lists claim IDs, or
   is `[]`. `created` and `updated` are UTC stamps of the form
   `2026-12-03T20:16:44Z`: write the clock's value
   (`date -u +%Y-%m-%dT%H:%M:%SZ`) in both, or leave both out and `wiki update`
   writes them. Never write a guessed time. Below the generated rows and the
   `***`, recent cards open with one bold sentence that says what the claim is,
   and then carry the sections `## Statement`, `## What it says`,
   `## What it does not give`, `## What was on file and what is new` with the
   search behind it ([[research]] "Collatz-specific"), `## Standing` with the
   dependency roles ([[weaving]] "The dependency-row duty"), `## How to verify`
   and `## Roadmap`. Older cards carry the same matter under bold paragraph
   leads. [[anatomy]] "Collatz-specific" states what the standing says when the
   card's author did not find the proof, and how a published theorem is named.
4. **Write the proof page.** `_proof.md` carries `name`
   (`theory/<area>/L<id>_<slug>/_proof`) and a `desc` that sketches the
   argument, with stamps as on the card. Its first lines link the card and say
   what the proof uses.
5. **Write the evidence.** `evidence/main.py` follows [[evidence]] "Local
   executable evidence" and the bullets on exit codes and checks above.
   `wiki update` creates `evidence/_index.md` with a placeholder `desc`; fill
   the `desc`, and below the `***` give the command, the runtime, the arithmetic
   model, what is checked and what is not.
6. **Write the Roadmap and reconcile.** [[anatomy]] "Claims" states what the
   Roadmap holds. In the same change, correct every page that calls the claim's
   question open ([[research]] "Collatz-specific").
7. **Run the checks, in this order.**

```sh
uv run --no-sync collatz ledger
uv run --no-sync wiki update --path wiki
uv run --no-sync wiki lint --path wiki
uv run --no-sync python wiki/theory/<area>/L<id>_<slug>/evidence/main.py
uv run --no-sync python wiki/theory/<area>/L<id>_<slug>/evidence/main.py --quick
uv run --no-sync collatz display-gate
uv run --no-sync collatz reflint
uv run --no-sync collatz gate
```

`collatz ledger` writes the claim's row into `wiki/lemmas.md` and
`wiki/standing.md`, and fails on a malformed card. The first `wiki update` adds
the stamps, the stub pages and the link rows; fill each `desc: ...` it leaves,
then repeat `wiki update` and `wiki lint` until lint prints "No issues found".
The evidence runs in both modes, and each run must exit 0. The display gate and
the reference linter read the whole tree; they are legs of the gate too, and
running them first finds their failures sooner. A change that also touches the
library or these conventions runs `wiki update` and `wiki lint` on that root as
well.
