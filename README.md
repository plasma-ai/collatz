# collatz

A campaign against the Collatz Conjecture.

A research repository working toward a proof or disproof of the Collatz
Conjecture: precise claims, proofs, refutations, research directions, and the
evidence needed to check them. Humans and agents can contribute using their
preferred tools.

**The conjecture remains open.** The corpus includes a Lean-proved reduction of
the conjecture to three named mathematical targets. Its other claims carry
explicit verification standing and remaining obligations.

Pursue consequential mathematical gaps and promising new routes. Existing
reductions and obstructions are useful prior knowledge, not restrictions on the
strategy. Sustained attacks own editable proof sketches. Collaborators may build
on explicit provisional premises; sharing or reusing a result does not trigger
an independent audit. Commission review when pivotal uncertainty threatens
substantial wasted effort. See the [research conventions](docs/anatomy.md).

## Where the problem stands and where to start

The corpus reduces the conjecture to three open claims. L526 excludes a second
cycle. L527 and L528 exclude divergent orbits according to whether the relevant
checkpoint depths tend to infinity or have a bounded subsequence.

Two other criteria use tier-0 results. Call a set invariant if membership is the
same for $x$ and its shortcut iterate $T(x)$. Every invariant set
[has a natural density](wiki/theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index.md).
[First-visit bounds](wiki/theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index.md)
make this density positive for every nonempty invariant set. Thus density one
for the basin of one would suffice. Alternatively, the
[product of meeting ratios](wiki/theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index.md)
must tend to $4/3$, taking the meeting cutoff to infinity before the cutoff on
starts. Both criteria remain open.

The routes compared in the
[common wall analysis](wiki/research/kills_and_linear_floor/common_wall.md) ask
how fast the least positive start grows for the parity words a counterexample
would need. Three forms of this question are the two-block problem at 9/8
(L9960), no pure tower, and no second cycle. On the first two, counts of sums of
orbit states reach the rate their integer range allows. On cycles the count of
near-critical words falls short of the determinant by a fixed rate, and neither
count decides whether a cycle exists. The pages on
[the rate at 9/8](wiki/research/kills_and_linear_floor/critical_rate_tie.md) and
[towers and cycles](wiki/research/kills_and_linear_floor/tower_and_cycle_ties.md)
say what is proved and where each route stops. Start with the
[open leads at the common wall](wiki/research/kills_and_linear_floor/open_leads.md),
ranked by what is known about each, each with its first step and stop test.

## Reading the corpus

Start with [the corpus anatomy](docs/anatomy.md), the conventions every page
follows, and the [mathematics index](wiki/_index.md). The
[research frontiers](wiki/research/frontiers.md) map the three open targets of
the Lean-proved reduction, the held reductions and obstructions, and the routes
toward them. The [library](library/_index.md) files the sources, each with its
digest and extracted results and with its PDF where the license permits, and its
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
- `paper/` — the LaTeX source of one paper collecting the project's results on
  the Collatz map; start with [paper/README.md](paper/README.md)
- `tools/` — the shared Python package (`import tools`), mathematical code,
  evidence harness, and repository checks behind the `collatz` command; start
  with [tools/README.md](tools/README.md)
- `tests/` — all Python tooling and repository tests, outside the mathematical
  corpus; start with [tests/README.md](tests/README.md)
- `scripts/` — standalone maintenance programs run from the repository root,
  such as the tier-2 carry-forward check; start with
  [scripts/README.md](scripts/README.md)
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
uv sync --locked --group test --group lint --group type
uv run --no-sync pre-commit install
uv run --no-sync wiki config --path wiki
uv run --no-sync wiki config --path library
uv run --no-sync wiki config --path docs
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
