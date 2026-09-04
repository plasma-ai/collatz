# AGENTS

Guidance for coding agents working in this repository — the corpus of an
ongoing, machine-audited attack on the Collatz Conjecture. Read `README.md`
first for what this repository is.

## Installation

- **Lean**: install [elan](https://github.com/leanprover/elan); the toolchain is
  pinned by `lean/lean-toolchain`. Then:

  ```sh
  cd lean
  lake exe cache get       # mathlib build cache (before building)
  lake build               # full build
  lake exe audit --check   # universal axiom audit + manifest freshness
  ```

- **Wiki tooling** (all three wiki roots: `math/`, `wiki/`, `helm/`):

  ```sh
  pipx install plasma-wiki
  wiki update --path math && wiki lint --path math
  wiki update --path wiki && wiki lint --path wiki
  wiki update --path helm && wiki lint --path helm
  git config merge.wiki.driver "wiki _merge %O %A %B %L %P"
  ```

  `math/lemmas.md` regenerates only when `tools ledger` runs, never as a side
  effect of a wiki sweep — run it after any claim edit, before
  `wiki update --path math`.

- **Tools** (the shared package, generators, reference linter):

  ```sh
  pip install -e tools && python -m pytest tools
  ```

- **Fractal** (to run agent campaigns): `pipx install plasma-fractal`.

- **Pre-commit** (everything outside `math/` and `lean/`, which are gated by
  their own layers' checks): `pipx install pre-commit && pre-commit install`.

- **Campaign operators**: the install lines above are for casual use — when a
  campaign is armed, tooling installs are governed by the tooling amendment in
  `helm/ledger.md`, and identity of a running tool is its path and its package's
  location, never a version string; assert provenance before trusting any
  instrument (`helm/runbook.md`).

## Orientation

Start at `helm/chart.md` (the current position and ranked routes), then
`wiki/anatomy.md` (the corpus law), then `math/lemmas.md` (the generated claim
ledger) and the area chapters. The node canon for campaigns is `wiki/nodes/`;
the templates it describes — the bytes a node is seeded from — are `nodes/`.

## Binding conventions

1. **The corpus law is `wiki/anatomy.md`** — claim anatomy, door vocabulary, the
   evidence contract, tier definitions, naming. It binds every write into
   `math/`.
2. **Tier honesty.** Tiers are warranted by this tree alone: 2 = kernel +
   whole-statement fidelity by non-author audit; 1 = survived independent
   fresh-context adversarial verification; 0 = author-recorded. Never assert a
   tier the tree cannot warrant; never promote your own work.
3. **Timelessness.** Corpus pages state what is true and why — never what
   happened when. The past is git's; the present is `helm/` (captain only,
   pruned not appended); scratch is `tmp/` (git-excluded).
4. **Verify by re-running.** Committed outputs carry zero evidentiary weight.
   Every claim's `evidence/main.py` exits 0 or the claim is not green.
5. **Generated views are never hand-edited**: `math/lemmas.md`,
   `lean/Manifest.json`, index link rows — fix the source, regenerate.
6. **Gates before commits.** Wiki roots: `wiki update` + `wiki lint` clean.
   Lean: `lake build` + `lake exe audit --check` green. Tools: pytest green.
   Everything: `tools ledger --check`, `tools reflint`, and `tools display-gate`
   clean. Pre-commit clean outside `math/` and `lean/`. One command runs the
   whole battery: `tools gate`.
7. **Claim ids** are `L<n>`, immutable, never reused; new ids mint from
   captain-allocated blocks issued by radio (ledger lint enforces uniqueness).
8. **No references to other worlds**: no machine-local paths, no session
   artifacts, no prior-campaign archives in committed content. The repository
   stands alone — nothing committed names a file outside its own tree.
