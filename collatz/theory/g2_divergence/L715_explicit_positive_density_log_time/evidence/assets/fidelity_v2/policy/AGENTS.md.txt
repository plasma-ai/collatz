# AGENTS

Guidance for agents working on the Collatz research corpus. Read `README.md`
first, then `wiki/anatomy.md` for the corpus conventions. The repository can be
used without Fractal; its optional instructions start at `campaign/AGENTS.md`.
Before choosing or attacking a research route, read `wiki/approach_vetting.md`.
Independent examinations follow their commissioned read set and verification
rules; general reading links do not expand that set.

Aim at solving meaningful mathematical problems. Sustained attacks own editable
proof sketches and may replace their decomposition or the existing strategy.
Scouting can precede a sketch. Collaborators may build on explicit provisional
premises; sharing or reusing a result does not trigger an independent audit.
Commission review when pivotal uncertainty threatens substantial wasted effort,
and preserve the exact standing of every retained result.

## Installation and checks

Install the shared tools and wiki tooling in your development environment:

```sh
pip install -e tools pytest-xdist
pipx install plasma-wiki
pipx install pre-commit
pre-commit install
git config merge.wiki.driver "wiki _merge %O %A %B %L %P"
```

Lean uses [elan](https://github.com/leanprover/elan) and the toolchain pinned in
`lean/lean-toolchain`:

```sh
(
  cd lean &&
  lake exe cache get &&
  lake build &&
  lake exe audit --check
)
```

The three wiki roots are `collatz/`, `wiki/`, and `campaign/guides/`. After
changing claims, regenerate the ledger before updating the mathematics wiki:

```sh
tools ledger
wiki update --path collatz && wiki lint --path collatz
wiki update --path wiki && wiki lint --path wiki
wiki update --path campaign/guides && wiki lint --path campaign/guides
tools gate --lean
```

`tools gate --lean` runs the complete repository battery. Without `--lean`, the
Lean checks are visibly skipped. Corpus checks require no Fractal installation.
Run expensive claim evidence separately when the change affects it; passing the
repository battery does not certify every mathematical computation.

## Orientation

- `collatz/lemmas.md` is the generated claim ledger.
- Look up one claim's row with `grep '^| L527 |' collatz/lemmas.md`; pinned to a
  revision, `git show REV:collatz/lemmas.md | grep '^| L527 |'`.
  `collatz/standing.md` is the compact generated table of claim standing.
- `collatz/theory/` holds precise claims, proofs, refutations, and evidence.
- `collatz/research/frontiers.md` maps research directions and obstructions.
- `collatz/library/` holds source documents, digests, and extracted results.
- `wiki/` extends these instructions with repository conventions and context.
- Read `wiki/math_authoring.md` (page mechanics and formatting) and
  `wiki/weaving.md` (how labeled links between claims, research, and sources are
  written) before writing corpus pages.
- `scripts/` holds durable standalone helpers; `tools/` holds the shared
  package.

## Binding conventions

1. **Corpus law.** `wiki/anatomy.md` governs mathematical contributions;
   `wiki/verification.md` defines independent verification. Research is
   free-form, but its established results, conjectures, and limitations must be
   distinguishable. Precise open and refuted claims belong in theory too.
2. **Tier honesty.** Tiers are warranted by this tree: 2 = Lean kernel proof
   plus independent whole-statement fidelity audit; 1 = independent,
   fresh-context adversarial verification; 0 = author-recorded. Never promote
   your own work or claim a tier the retained evidence cannot support.
3. **Timelessness.** Retained pages explain the mathematics and reusable
   procedures. Run logs, active assignments, budgets, queues, and session notes
   belong in ignored `tmp/`, local runtime storage, or outside the repository. A
   fresh clone must need no previous-run cleanup.
4. **Re-runnable evidence.** Verify a claim by running its `evidence/main.py`.
   Cached success output warrants nothing. Preserve necessary witnesses, exact
   inputs, and independent verification records with the mathematical claim. A
   path change must not change a check or the statement it audited.
5. **Generated views.** Never hand-edit `collatz/lemmas.md`,
   `collatz/standing.md`, `lean/Manifest.json`, or wiki index link rows. Fix
   their source and regenerate.
6. **Gates before commits.** Wiki update and lint must be clean on all three
   roots; tools tests, ledger freshness, reference checks, display checks, and
   pre-commit must pass. Lean changes require build and axiom audit. Use
   `tools gate --lean` for the full battery.
7. **Claim IDs.** `L<n>` IDs are immutable and never reused. Coordinate new
   allocations with the maintainers before parallel work; uniqueness is checked
   by the ledger. Existing claims retain their IDs when moved.
8. **Self-contained corpus.** Committed content must not depend on machine-local
   paths, private session artifacts, or prior campaign archives. Mathematical
   references and their required evidence must remain accessible to a reader of
   the repository.
