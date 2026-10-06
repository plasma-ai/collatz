---
name: sources
desc: |
  Read the converted paper beside a library PDF, compare its renderings, repair
  a garbled passage from the PDF, and, as an admiral, bring in a paper the
  library does not hold.
tags: []
sources: []
created: 2026-09-23T00:00:00Z
updated: 2026-09-23T00:00:00Z
---

# sources

***

The library PDF is the canonical source of a paper, and the corpus cites it by
page and theorem number as [corpus anatomy](../../docs/anatomy.md#library-cards)
prescribes. Beside every PDF the converter keeps a Markdown reading copy, so a
node can search and read the paper's own words without opening the PDF for every
sentence. This page says what that copy is, how to read it during a run, which
tool commands a node may run, how an admiral brings in a paper the library does
not hold, and how to repair a passage that reads wrong. The reading copy is an
aid and never the citation. [[research]] owns the use of primary sources in an
attack; this page adds nothing to what a node may claim from them.

## Know what sits beside the PDF

A source folder `library/<folder>/` holds the PDF `<stem>.pdf`, the source card
`_index.md` and the result pages written in the corpus's own words, and, written
by the converter, the canonical conversion `<stem>.md` at the PDF's stem beside
the PDF. The canonical is a plain file, not a wiki page. It is the one place the
paper's own words are kept in full, and when it disagrees with the PDF, the PDF
wins. The converter's working directory `.convert/<stem>/` holds one rendering
per converter: `marker.md` from the PDF's text layer, `marker2-ocr.md` from the
page images, and, when the folder carries the arXiv sidecars `.arxiv/`, `.tex/`
and `.html/`, `pandoc-html.md` and `pandoc-tex.md` from the arXiv source. Three
record files sit with the renderings. `_state.json` says which rendering seeded
the canonical, how similar each other rendering is to it, whether the PDF is a
scan, and the stamps of the sidecars it read. `_history.jsonl` is the
converter's ledger. `_notes.md` is the review record of every hand repair.

The folder tells a sidecar-sourced work from a PDF-only one. A work with
sidecars was seeded from `pandoc-html`, or from `pandoc-tex` when the HTML
rendering is missing, and its mathematics is the source's own LaTeX, so a
formula there is the author's. A purchased or scanned copy, about two thirds of
the library, carries no sidecars and only PDF-based renderings: a text-layer PDF
is seeded from `marker`, or from `marker2-ocr` when triage judged the layer's
mathematics unreadable, and a scanned PDF from `marker2-ocr`, its only good
rendering. `_state.json` names the seed and the scan flag, so a node need not
infer them. A garbled seed in a PDF-only work can be compared with the other
readings but never with a source.

## Read the canonical, then the renderings, then the PDF

Start from the canonical `<stem>.md`: it carries the accumulated hand repairs
and is the reading the library has settled on. When a passage reads wrong, a
formula that does not parse, a line that is missing, a hypothesis that ends
mid-sentence, open the other renderings under `.convert/<stem>/` and run
`mdconvert diff WORK`, where WORK is the canonical `<stem>.md` or its work
directory `.convert/<stem>/`. With no rendering named, it shows the seed
rendering against the canonical, which is the accumulated hand edits; with one
rendering named, that rendering against the canonical; with two, the first
against the second; `--word` diffs by word. Then open the PDF page that decides:
pymupdf from the mdconvert install gives a page's text or its image when the PDF
is the arbiter.

Each rendering is good for something. `pandoc-html.md` and `pandoc-tex.md` carry
the author's own LaTeX, so they settle a formula in a sidecar-sourced work.
`marker.md` reads the PDF's text layer and keeps the paper's words where that
layer is good. `marker2-ocr.md` reads the page images; it is the reading to
consult when the text layer is broken and the only good one for a scan. Two
renderings that agree against the canonical are evidence for a repair; the PDF
page is the proof. Whatever the reading copy says, cite the PDF by page and
theorem number as the corpus does.

## Run the read-only commands

During a run every node reads with the conversion tools, and only an admiral
writes with them, under the next section. The read-only `mdconvert` commands are
exactly `mdconvert diff [--word] WORK [A] [B]`,
`mdconvert state [--at TIMESTAMP] WORK`, which prints the work's state folded
from its ledger, `mdconvert check [TREE]` without `--repair`, which checks the
tree's ledger and hash invariants, and
`mdconvert status [--source SOURCE_DIR] [TREE]`, which counts the works, names
the most divergent ones and lists the failures. The renderings and `_state.json`
may be read directly. None of the read-only commands takes a lock; only a
writing command (`convert`, `seed`, `check --repair`, `clean`, `prune`) holds a
folder lock, so nodes reading a tree at the same time never collide. Of the
writing commands an admiral runs `convert` alone, in the one form the next
section gives; `seed`, `resolve`, `check --repair`, `repair`, `clean`, `prune`,
`ignore`, `track` and `install` are the maintainers' and are never run by a
node.

For `arxiv` the read-only command is `arxiv status --offline`, which reads the
stamps and the records and takes no lock; plain `arxiv status` asks arXiv, and
`add`, `pull`, `repair` and `clone` write. Every online command shares one paced
connection with every other `arxiv` run under the same home directory, which
every campaign node shares, because arXiv blocks the whole address after a
burst: a run that finds arXiv busy waits by itself, silently, and takes its turn
(the tool's README states the pacing). An admiral runs `add`, `pull` and the
online `status` during a run under the next section, and so does a librarian
whose commission grants the paper work, since its charter's inventory step is
authorized source acquisition. Every other station, scout, crew, surveyor,
shipwright and engineer, and a librarian without that grant, asks its admiral
for a paper through the clarification route, naming the arXiv id and the use,
and the captain brings requested papers in at wave boundaries ([[captain]] "The
wave boundary"). Run `add`, `pull -y` and the online `status` with `-v` after
the subcommand (`arxiv add -v <id> <path>`) and a command timeout of at least
twenty minutes, or in the background with polling; a run that prints a waiting
line (`waiting for another arxiv run (pid <n>)`,
`waiting <n> s before asking again`) is working, so never kill it and never
retry around it. The tool's own messages say what to do:

- `Another arxiv run (pid <n>) holds the network lock ('<path>') and has made no progress for 600 s`,
  or holds `<slug>.pdf` or `arXiv:<id>` likewise: run `<n>` is stuck. Do not
  rerun in a loop and never kill another node's process; report it through the
  clarification route and carry on without the paper.
- `arXiv is failing every request; stop and wait before retrying.` or
  `arXiv is refusing every request`: no online `arxiv` command for at least ten
  minutes; `arXiv asked for a pause with <n> s left`: wait at least that long. A
  sooner rerun stops at once without asking; carry on with other work.
- `changed on disk since the census (rerun)` on a `pull` row: rerun the pull. An
  offline `status` can read a paper another run is installing as half-installed;
  rerun it after that command ends and never fix the paper by hand. Two nodes
  adding one id take turns, which is expected.

Never remove the lock file, anything under the cache's `locks/` folder or the
cache itself while any `arxiv` run is active, and never delete the cache to get
past a stop, since it holds the pause arXiv asked for. Keep the shared home
directory and environment: no `HOME`, `XDG_CACHE_HOME`, `ARXIV_BASE_URL`,
`ARXIV_REQUEST_GAP`, `ARXIV_IMAGE_GAP` or proxy override for `arxiv`, since a
run elsewhere paces alone and a run on another server shares the stops. Online
`status` only on the paths just added or pulled; a routine check is
`arxiv status --offline -r library`, since a whole-library online status is
hours of shared arXiv time. If `mdconvert` reports that the output tree is
locked, wait a minute and rerun; never remove its lock file either.

## Bring in a paper as an admiral

Every admiral may bring in a paper the library does not hold during its normal
work, when its commission's write scope names the paper folders and the
generated rows below ([[commissioning]] "Authority and boundaries"); a librarian
whose commission grants the paper work follows the same four rules, and a leaf,
or a librarian without that grant, asks its admiral, as the previous section
says. The fetch takes a minute or two; a one-paper farm pass can take a quarter
of an hour or more on cold containers, so start it early in a step, and a pass
cut off at a step's end is rerun with the same command in the next step, since
the converter finishes the remaining works. Four rules hold.

1. **Check the library at the base first, and reuse a paper already there.**
   `arxiv status --offline -r library` and `git ls-files library | grep <slug>`
   read the worktree's holdings without a lock, and
   `grep -rl '"id": "<arXiv id>"' library/*/.arxiv/` finds a paper by its
   record. A paper another node landed after this node forked arrives at the
   next continuation's PREPARE, and a paper the captain brought in at a wave
   boundary is on `main` for the next wave. The same paper added on two branches
   conflicts on every file of its folder at the landing, because the converter's
   records and the record's fetched date carry run stamps, and the conflict is
   resolved by taking one side whole, so the check spares the landing that work.
   Name the slug in the commit summary so a duplicate is recognized at the
   landing.

2. **Fetch under the slug.** The repository names a source by its folder's slug,
   `library/<slug>/<slug>.pdf`
   ([corpus anatomy](../../docs/anatomy.md#library-cards)), and `arxiv add`
   completes a PDF under its own stem, so the fetch lands the slug directly from
   an empty marker, run from the worktree root:

   ```sh
   mkdir -p library/<slug>
   : > library/<slug>/<slug>.pdf
   arxiv add -v <arXiv id> library/<slug>/<slug>.pdf
   ```

   A file that does not read holds no version, so arXiv's newest version
   replaces the marker, and the record `.arxiv/<slug>.json` and, when arXiv
   serves them, the TeX bundle `.tex/<slug>/` and the HTML page `.html/<slug>/`
   land beside it. Nothing else in the repository changes: the tool's cache and
   its lock files live under the user's cache directory. `arxiv pull -y <path>`
   brings a held paper to its newest version when the work needs it, and the
   record keeps the previous one. `arxiv clone` lands the PDF under the arXiv
   id's stem and never renames, so it is not a node's command.

3. **Convert on the farm, never on this host.** The one conversion command a
   node runs is exactly

   ```sh
   mdconvert convert --remote -y library/<slug>/
   ```

   from the worktree root, with the paper's own folder as the root. `--remote`
   runs every heavy converter on the deployed farm while every write stays
   local; a pass without it loads the converter's models on the host, whose
   memory is the brake's budget ([[captain]] "The brake"), and the tool does not
   refuse that, so the flag is the guarantee and `convert` is never run without
   it. The farm preflight refuses a stale or incomplete farm at exit 2 before
   any dispatch, so a farm failure ends the command and falls back to nothing;
   `-y` skips the cost prompt, which a headless node cannot answer. The folder
   root matters too: a pass rooted at `library/` rewrites every work's
   `_state.json` in a fresh worktree. The pass writes the canonical `<slug>.md`
   and `.convert/<slug>/`, whose tracked records are `_state.json` and
   `_history.jsonl` (`library/.gitignore` already keeps the renderings out), and
   a `.mdconvert.lock` that exists while the pass runs and is git-ignored. The
   farm's GPU time sits outside the campaign cap and counts against the
   conversion budget the owner sets; the next section prices it from the paper's
   record, and the captain keeps the estimate ([[captain]] "Spend rules").

4. **Write the card, then regenerate the views.** The source card `_index.md`,
   with its `license` key from the record
   ([tools](../../docs/tools.md#license-audit-contract)), and the result pages
   in the corpus's own words are authored like any source's
   ([corpus anatomy](../../docs/anatomy.md#library-cards)). Then run, from the
   worktree root, `uv run --no-sync wiki update --path library`, as
   [AGENTS](../../AGENTS.md) "Checks" says. This writer, not the paper tools,
   makes the one generated change outside the paper's folder: the card's link
   row in `library/_index.md`. It is regenerated from the tree, so when two
   branches adding papers conflict on it at a landing, the writer is rerun on
   the merged tree and no row is merged by hand; the gate fails on a stale one.
   Two hand edits outside the folder remain, each only when its case arises: a
   path line in `.gitattributes` under the Git LFS rule, for a landed file over
   1 MB that no pattern covers, and an exclude line in
   `library/.wiki/settings.json` for a canonical whose stem the patterns there
   do not cover (they cover `author_year_slug.md`), so that the canonical stays
   out of the library wiki
   ([corpus anatomy](../../docs/anatomy.md#library-cards)); two branches that
   both add one keep both lines.

## Price a conversion from its record

A farm pass bills GPU time that no engine or harness figure counts, outside the
campaign cap and against the conversion budget the owner sets, and the paper's
own converter ledger prices it. Under `--remote` the seven hosted converters run
on the farm and bill: `docling`, `glm-ocr`, `marker`, `marker-ocr`, `marker2`,
`marker2-ocr` and `olm-ocr`. Everything else in a record is local and bills no
GPU time: `pymupdf`, `markitdown`, `anydoc`, `opendataloader`, `pandoc-html`,
`pandoc-tex`, `inspector`, and `repair`, a model call priced in USD on its own
lines and not a conversion. Every hosted converter runs on one GPU class at 0.80
USD per GPU-hour, the rate the converter's own estimate uses. A container bills
its whole lifetime: the start, with the image and the model load, which a
converter's ledger `seconds` leave out, since the clock starts after the models
load (`olm-ocr`, resumable, is the exception whose `seconds` include its engine
starts); the job, the `seconds` of each `convert` line, ok or error alike, so a
retried converter bills each line; and an idle tail of 300 seconds after its
last job, the farm's setting. Containers are per hosted converter per pass and
are shared by every work in the pass, so an admiral's one-paper pass pays each
tail in full. Per paper, the farm seconds are the sum of `seconds` over the
record's `convert` lines whose converter is one of the seven, the containers are
the distinct run and converter pairs among them, and
`usd = (farm seconds + 420 x containers) / 3600 x 0.80`, where the 420 seconds
per container are the 300-second tail plus a 120-second allowance for the model
load the record does not hold, the estimate's loose end, worth tens of cents per
paper. One command prices a record, from the worktree root with `jq` 1.6 or
later:

```sh
jq -Rn --arg since 2026-10-06T00:00:00Z '[inputs|fromjson?|select(.event=="convert" and .seconds!=null and .timestamp>=$since and (.converter|IN("docling","glm-ocr","marker","marker-ocr","marker2","marker2-ocr","olm-ocr")))] | (map(.seconds)|add//0) as $run | (map([.run,.converter])|unique|length) as $n | {farm_seconds:$run, containers:$n, usd:((($run+420*$n)/3600*0.80)*100|round/100)}' library/<paper>/.convert/<stem>/_history.jsonl
```

Set `--arg since` to the launch instant, in UTC in the ledger's own timestamp
format, so that a re-converted old paper counts only its new lines, or to
`1970-01-01T00:00:00Z` for a paper's whole record; the path is the paper's
record, `library/<slug>/.convert/<slug>/_history.jsonl` here. The library's
`abouzaid_2006_jtnb`, converted in three passes (`marker` twice, `marker2-ocr`
twice, `glm-ocr` once), prices over its whole record at 376.9 farm seconds, 5
containers and 0.55 USD, its four `repair` lines excluded; a single pass over a
paper of ten to twenty pages with the standard lineup comes to about 0.3 to 0.5
USD, and a scan or a long book says so in its seconds. At each wave boundary the
captain sums the `usd` field over the papers converted since launch, counts the
owner's fallback figure for any paper whose record cannot be priced, and checks
in with the owner when the estimate reaches the conversion budget the owner sets
([[captain]] "Spend rules").

## Fix a garbled passage and record it

A node that finds a garbled passage and needs it right edits the canonical
`<stem>.md` itself, using only words the PDF has: the sibling renderings are
evidence, the PDF is the arbiter. No paraphrase, no summary, no invented text; a
passage that cannot be read is left as it stands and noted. Then append an entry
to `.convert/<stem>/_notes.md`, creating the file when it is absent and never
editing an earlier entry: one `##` heading with the UTC time, the role and the
scope; bullets of what changed and why, each with its page number; and an
`Open:` bullet for what was not reviewed. The one exception is the one-time
removal of the `canonical after` digest lines that earlier entries carried.

```markdown
## <UTC time> <role>: <scope>

- Page <n>, <label>: <what changed and why, naming the rendering or the PDF>.
- Open: <what was not reviewed>.
```

That edit makes the work curated, and the converter never rewrites a curated
canonical, so the repair survives every later conversion pass. Never edit
anything else under `.convert/`, the sidecar directories, `_state.json` or
`_history.jsonl`. The fix lands through the node's own gate like any other
change, with the notes file beside it.

## Know the converter's words

A **seeded** canonical is one the converter wrote from one rendering, the seed,
named in `_state.json`. A **curated** canonical has been edited by hand since it
was seeded, so its bytes differ from its seed rendering; the converter never
rewrites it (only an explicit `mdconvert seed -f` does, and a node never runs
that), and its repairs are recorded in `_notes.md`. An **unseeded** canonical
was written before the converter and has no seed on record; the converter reads
it that way until it supersedes it. A **scanned** PDF has no usable text layer,
so `marker2-ocr` is its only good rendering; the flag is in `_state.json`. The
**(ocr)** verdict is triage's judgment on a text-layer PDF whose layer's
mathematics is unreadable, so the canonical is seeded from `marker2-ocr` instead
of `marker`.

## Install the tools on a fresh machine

The tools are on the campaign machine's PATH. A fresh machine installs them
with:

```sh
uv tool install --python 3.13 'plasma-mdconvert @ git+https://github.com/plasma-ai/mdconvert.git@main'
uv tool install --python 3.13 'plasma-arxiv @ git+https://github.com/plasma-ai/arxiv.git@main'
```

Python 3.11 to 3.13 is the range both accept. The maintainers upgrade every
`arxiv` install together, with no `arxiv` run active (`pgrep -fl plasma-arxiv`
prints nothing), with `uv tool upgrade --reinstall plasma-arxiv`; a node never
upgrades a tool. No extras are needed for reading: `diff`, `status`, `state` and
`check` use only the core install. An admiral's farm pass needs the converter's
`modal` extra and the farm's credentials, which the campaign machine carries and
the maintainers set up before a run; a node never deploys the farm.
