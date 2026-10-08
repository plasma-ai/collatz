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
substantial wasted effort. See the [research conventions](docs/anatomy.md).

## Reading the corpus

Start with [the corpus anatomy](docs/anatomy.md), the conventions every page
follows, and the [mathematics index](wiki/_index.md). The
[research frontiers](wiki/research/frontiers.md) map the three open targets of
the Lean-proved reduction, the held reductions and obstructions, and the routes
toward them. The [library](library/_index.md) files the sources, each with its
PDF, digest, and extracted results, and its
[reading routes](library/reading_routes.md) lead from a mathematical question to
the relevant papers; [research](wiki/research/_index.md) holds free-form working
notes, [theory](wiki/theory/_index.md) holds precise project claims at every
status with their arguments and local evidence, and
[problems](wiki/problems/_index.md) records the problems the corpus tracks with
the results claimed about them. The generated [claim ledger](wiki/lemmas.md)
lists every claim's exact statement, status, and tier, and the
[standing table](wiki/standing.md) repeats the rows with a readable name in
place of the statement. The [repository guidance](docs/_index.md) explains how
to read, contribute to, and verify the corpus.

## Layout

- `wiki/` — the mathematics wiki, a
  [plasma-wiki](https://github.com/plasma-ai/wiki) named `wiki`
  - `problems/` — one folder per problem the corpus tracks, its page recording
    the statement and standing and its claim pages recording the results claimed
    about it
  - `research/` — free-form working notes: approaches, attempts, useful partial
    results, and dead ends
  - `theory/` — precise project claims at every status, with their arguments and
    local evidence
- `library/` — the sources, a second plasma-wiki named `library` beside the
  mathematics wiki: source documents, digests, and individually addressable
  source results, one folder per source
- `docs/` — repository rules and conventions, extending `AGENTS.md`; start with
  [the corpus anatomy](docs/anatomy.md)
- `lean/` — the Lean project and its universal axiom audit; start with
  [lean/README.md](lean/README.md)
- `tools/` — the shared Python package (`import tools`), mathematical code,
  evidence harness, and repository checks behind the `collatz` command; start
  with [tools/README.md](tools/README.md)
- `tests/` — all Python tooling and repository tests, outside the mathematical
  corpus
- `scripts/` — standalone maintenance programs run from the repository root,
  such as the tier-2 carry-forward check; start with
  [scripts/README.md](scripts/README.md)
- `campaign/` — optional templates and the reference wiki in `campaign/guides/`;
  start with [campaign/README.md](campaign/README.md)
- `pyproject.toml` and `uv.lock` — the single Python project configuration and
  retained dependency lockfile

## Development

Reading the corpus requires no build. PDF attachments and data assets over 1 MB
use Git LFS. Install Git LFS and run `git lfs install` before cloning; in an
existing clone whose files contain LFS pointer text instead of their bytes, run
`git lfs install` inside the clone, then `git lfs pull`. After the environment
below is set up, run `uv run --no-sync collatz install-hooks` last: it replaces
Git LFS's own pre-push hook with the repository's, which performs the LFS upload
itself (see [AGENTS.md](AGENTS.md)). The tracked `.gitattributes` defines this
storage policy.

From the repository root, set up the repository-local Python environment and the
wiki merge drivers, then run the repository gate:

```sh
uv sync --group test --group lint --group type
uv run --no-sync pre-commit install
uv run --no-sync wiki config --path wiki
uv run --no-sync wiki config --path library
uv run --no-sync wiki config --path docs
uv run --no-sync wiki config --path campaign/guides
uv run --no-sync collatz gate
```

The gate checks the repository and never runs mathematical evidence. Verify a
claim by running its `evidence/main.py`; cached success output warrants nothing.
`uv run --no-sync collatz evidence --select <owner path>` runs an owner's entry
points and writes a private report under ignored `tmp/evidence/`; without
`--select` it runs them all, and it gates nothing. [Evidence](docs/evidence.md)
"Local executable evidence" states the contract that evidence follows.

Verification tiers describe the scrutiny the retained record supports:

- **2:** a Lean proof passing the axiom audit, any compiler axioms recorded on
  the card as `assumes: compiler`, plus an independent whole-statement fidelity
  audit.
- **1:** independent, fresh-context adversarial verification.
- **0:** author-recorded.

[The corpus anatomy](docs/anatomy.md) "Tiers" states the complete warrant for
each tier and [verification](docs/verification.md) defines independent
verification. [AGENTS.md](AGENTS.md) states the binding conventions, the Python
tooling and the full check sequence, including the opt-in Lean leg, and
[tools](docs/tools.md) "Gate battery contract" states the gate's rules.
