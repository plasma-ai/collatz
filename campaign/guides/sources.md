---
name: sources
desc: |
  Read the converted paper beside a library PDF, compare its renderings with
  the read-only conversion commands, and repair a garbled passage from the PDF.
tags: []
sources: []
created: 2026-09-23T00:00:00Z
updated: 2026-09-23T00:00:00Z
---

# sources

***

The library PDF is the canonical source of a paper, and the corpus cites it by
page and theorem number as [corpus anatomy](../../wiki/anatomy.md#library-cards)
prescribes. Beside every PDF the converter keeps a Markdown reading copy, so a
node can search and read the paper's own words without opening the PDF for every
sentence. This page says what that copy is, how to read it during a run, which
conversion commands a node may run, and how to repair a passage that reads
wrong. The reading copy is an aid and never the citation. [[research]] owns the
use of primary sources in an attack; this page adds nothing to what a node may
claim from them.

## Know what sits beside the PDF

A source folder `collatz/library/<folder>/` holds the PDF `<stem>.pdf`, the
source card `_index.md` and the result pages written in the corpus's own words,
and, written by the converter, the canonical conversion `<stem>.md` at the PDF's
stem beside the PDF. The canonical is a plain file, not a wiki page. It is the
one place the paper's own words are kept in full, and when it disagrees with the
PDF, the PDF wins. The converter's working directory `.convert/<stem>/` holds
one rendering per converter: `marker.md` from the PDF's text layer,
`marker2-ocr.md` from the page images, and, when the folder carries the arXiv
sidecars `.arxiv/`, `.tex/` and `.html/`, `pandoc-html.md` and `pandoc-tex.md`
from the arXiv source. Three record files sit with the renderings. `_state.json`
says which rendering seeded the canonical, how similar each other rendering is
to it, whether the PDF is a scan, and the stamps of the sidecars it read.
`_history.jsonl` is the converter's ledger. `_notes.md` is the review record of
every hand repair.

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

## Run only the read-only commands

During a run a node uses the conversion tools read-only. The read-only
`mdconvert` commands are exactly `mdconvert diff [--word] WORK [A] [B]`,
`mdconvert state [--at TIMESTAMP] WORK`, which prints the work's state folded
from its ledger, `mdconvert check [TREE]` without `--repair`, which checks the
tree's ledger and hash invariants, and
`mdconvert status [--source SOURCE_DIR] [TREE]`, which counts the works, names
the most divergent ones and lists the failures. The renderings and `_state.json`
may be read directly. None of the read-only commands takes a lock; only a
writing command (`convert`, `seed`, `check --repair`, `clean`, `prune`) holds a
folder lock, so nodes reading a tree at the same time never collide. Everything
else writes and is never run by a node, for its farm cost and the tree lock:
`convert`, `seed`, `resolve`, `check --repair`, `clean`, `prune`, `ignore`,
`track` and `install`.

For `arxiv` the read-only command is `arxiv status --offline`; plain
`arxiv status` takes the network lock and asks arXiv. `add`, `pull`, `repair`
and `clone` all write, and the CLI holds one machine-wide network lock while
arXiv blocks the whole address after a burst, so online arXiv work belongs to
the pre-run passes and never to a node.

## Fix a garbled passage and record it

A node that finds a garbled passage and needs it right edits the canonical
`<stem>.md` itself, using only words the PDF has: the sibling renderings are
evidence, the PDF is the arbiter. No paraphrase, no summary, no invented text; a
passage that cannot be read is left as it stands and noted. Then append an entry
to `.convert/<stem>/_notes.md`, creating the file when it is absent and never
editing an earlier entry: one `##` heading with the UTC time, the role and the
scope; a `canonical after: sha256 <hex>` line, from `shasum -a 256` of the
canonical as left; bullets of what changed and why, each with its page number;
and an `Open:` bullet for what was not reviewed.

```markdown
## <UTC time> <role>: <scope>

canonical after: sha256 <hex>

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

Python 3.11 to 3.13 is the range both accept. No extras are needed for reading:
`diff`, `status`, `state` and `check` use only the core install.
