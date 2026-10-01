# collatz

A campaign against the Collatz Conjecture.

A research repository working toward a proof or disproof of the Collatz
Conjecture: precise claims, proofs, refutations, research directions, and the
evidence needed to check them. Humans and agents can contribute using their
preferred tools. [Campaign](campaign/README.md) provides optional stations and
guides for agent campaigns using
[Fractal](https://github.com/plasma-ai/fractal), an agent-orchestration harness
installed separately.

**The conjecture remains open.** The corpus includes a Lean-proved reduction of
the conjecture to three named mathematical targets. Its other claims carry
explicit verification standing and remaining obligations.

Pursue consequential mathematical gaps and promising new routes. Existing
reductions and obstructions are useful prior knowledge, not restrictions on the
strategy. Sustained attacks own editable proof sketches. Collaborators may build
on explicit provisional premises; sharing or reusing a result does not trigger
an independent audit. Commission review when pivotal uncertainty threatens
substantial wasted effort. See the [research conventions](wiki/anatomy.md).

## Reading the corpus

Start with the [mathematics index](collatz/_index.md) and the
[research frontiers](collatz/research/frontiers.md). The generated
[claim ledger](collatz/lemmas.md) links each claim's precise statement, status,
and verification tier. The [repository wiki](wiki/_index.md) explains how to
read, contribute to, and verify the corpus.

For literature, use the [reading routes](collatz/library/reading_routes.md) to
find relevant papers, books, and extracted results for a mathematical question.
Source cards distinguish inspected statements from proposed applications.

Some central results and targets:

- **The reduction.** L315 states the equivalence between the conjecture for the
  original map C(x) = x/2 (x even), 3x + 1 (x odd), which L1 calls the charter
  map, and the conjunction of the no-nontrivial-cycles target L526, the tower
  target L527, and the top-density target L528. See
  [L315](collatz/theory/spine_potential/L315_reaching_one_iff_kills/_index.md).
- **The wall.** Separator results describe the information a decisive method
  must consume, including sign data at unbounded germ scales and the aperiodic
  bulk outside periodic cores. See the
  [wall chapter](collatz/theory/wall/_index.md).
- **Divergence research.** The summability reduction L565, CARRY four-gap
  reduction L566, and coset-minimum reduction L568 organize several remaining
  research directions. Their claim pages distinguish established reductions from
  the open steps needed to resolve the conjecture.

## Layout

| Directory           | Contents                                                                                                                                       |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `collatz/library/`  | Source documents, digests, and individually addressable source results.                                                                        |
| `collatz/research/` | Approaches, experiments, obstructions, and useful continuations.                                                                               |
| `collatz/theory/`   | Precise claims at every status, with proofs, refutations, and evidence.                                                                        |
| `wiki/`             | Repository conventions and context, extending `AGENTS.md`; start with [the corpus anatomy](wiki/anatomy.md).                                   |
| `lean/`             | The Lean project and its universal axiom audit.                                                                                                |
| `tools/`            | The shared Python package (`import tools`), mathematical code, evidence harness, and repository checks, exposed through the `collatz` command. |
| `tests/`            | All Python tooling and repository tests, outside the mathematical corpus.                                                                      |
| `campaign/`         | Optional templates and the reference wiki in `campaign/guides/`; start with [campaign/README.md](campaign/README.md).                          |

The mathematics is one wiki with three subject directories. An open or refuted
claim still belongs in `theory/`; exploratory work belongs in `research/` and
links to its target claims. Operational logs, assignments, and live budgets
belong in ignored local storage. A fresh clone contains the knowledge needed to
continue the research without cleaning up a previous run.

PDF attachments and data assets over 1 MB use Git LFS. Install Git LFS and run
`git lfs install` before cloning; in an existing clone whose files contain LFS
pointer text instead of their bytes, run `git lfs install` inside the clone,
then `git lfs pull`. Run `collatz install-hooks` afterwards: it replaces Git
LFS's own pre-push hook with the repository's, which performs the LFS upload
itself (see [AGENTS.md](AGENTS.md)). The tracked `.gitattributes` defines this
storage policy.

## Verification

The root `pyproject.toml` owns the `collatz-tools` distribution (import `tools`,
CLI `collatz`), dependencies, and Python check configuration. The tracked root
`uv.lock` pins the environment. From the repository root, install the
development groups into `.venv/`:

```sh
uv sync --group test --group lint --group type
```

See [AGENTS.md](AGENTS.md) for the Lean toolchain and wiki tooling setup.

```sh
# Fetch the mathlib cache, then run the Lean gate: build, axiom audit, and
# self-test stamp validation.
(cd lean && lake exe cache get && scripts/gate.sh)

# From the repository root, run a particular claim's evidence.
uv run --no-sync python collatz/theory/<area>/<claim>/evidence/main.py --quick

# Check the full repository, including Lean.
uv run --no-sync collatz gate --lean
```

Some evidence programs offer `--quick`; their documentation defines its scope
and the cost of the full check. The repository gate does not run every claim's
mathematical computation. Cached success output carries no evidentiary weight.
The root pytest suite collects only `tests/` and package doctests in `tools/`.
The optional campaign station deployment validator runs separately, not through
pytest or the repository gate.

Verification tiers describe the scrutiny the retained record supports:

- **2:** a Lean proof passing the axiom audit, with any compiler assumption
  recorded on the card, and independent audit of whole-statement fidelity.
- **1:** independent, fresh-context adversarial verification.
- **0:** author-recorded work.

The [corpus law](wiki/anatomy.md) states the complete warrant for each tier; the
[verification standard](wiki/verification.md) explains the review requirements.
Useful witnesses, exact inputs, and independent mathematical assessments remain
part of the corpus so readers can inspect and rerun the work.
