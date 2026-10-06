---
name: commissioning
desc: |
  Start one useful assignment: choose a station, supply reachable inputs
  and authority, compose the chain, set limits, inspect the rendered node,
  and launch it.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-09T19:29:37Z
---

# commissioning

***

A station supplies a superset of steps. A commission supplies the actual
problem, authority, inputs, resources, and completion condition, and decides
which optional modules run. Begin with one leaf when one worker can do the job;
use an [[stations|admiral]] when ownership of a combined program decision and
its interfaces is the useful product. This guide commissions no work and
supplies no budget.

Choose among admiral, scout, crew, surveyor, shipwright, engineer, and librarian
by the commissioned product. Crew and scout can use computation, and early Lean
when the commission allows it; shipwright owns dedicated formalization of
independently examined mathematics, engineer owns a specified computational
product or execution, and librarian owns source holdings, digests, and canonical
extraction. Their separate recipes do not require splitting one useful
assignment across nodes. Use the [station contracts](../stations/README.md) for
the input contract and routing; each station README carries its step table and
worked recipes.

## Write the commission

Use concise prose that a cold worker can act on. Include:

- **Problem and value.** State the target, why the requested work matters, and
  the starting mathematical record. A sustained attack has an editable proof
  route; a scout may be seeking the first route. State whether each proposed
  implication is held, conditional, or open. Cite corpus pages by path and
  heading instead of restating their mathematics, so that the worker reads the
  page and the commission cannot drift from it. Read [[research]] for the
  working method.
- **Authority and boundaries.** Supply the applicable user instruction and
  delegated discretion, the authored surfaces, and any prohibited actions. The
  write scope names the node's own `.fractal/<node>/` tree, its checkpoint
  directory, so that a node does not read its own checkpoint writes as a scope
  breach. Separate source edit sites from generated views that must be checked.
  Name in the write scope every generated row the authored edits produce, by
  path or by the writer that regenerates it, including the `_index.md` link rows
  that `wiki update` rewrites under each root the edits touch and the ledger
  rows of `wiki/lemmas.md` and `wiki/standing.md` that `collatz ledger`
  regenerates when a claim card changes. Every admiral may bring in a paper the
  library does not hold ([[sources]] "Bring in a paper as an admiral"), so an
  admiral's write scope names the paper folders `library/<slug>/` it adds and
  the generated rows a paper produces, which that section lists; a librarian's
  names them only when its commission grants the paper work, and a leaf's names
  neither, since a leaf asks its admiral for a paper. A node reads an unnamed
  regenerated row as a scope breach and stops at it to ask. When the authored
  edits can land a data asset over 1 MB, name in the write scope the
  `.gitattributes` path line that the Git LFS rule in [AGENTS](../../AGENTS.md)
  requires, and nothing else in that file. A node allocates no claim ID beyond
  those its commission grants; for another it requests one through the
  clarification route with the exact statement, its area, and its dependencies
  and their standing, and files the card only after the allocation reaches its
  inbox. The granted claim directory then enters the write scope; until then the
  result stays on its research page. State the node's web and network authority:
  only the surveyor's bundle and charter disable web search, as the
  [station contracts](../stations/README.md) record, so on every other station a
  ban binds through the commission text alone. Publication and external
  communication require their applicable authority; a template is not a grant.
  Existing authorization remains valid for its task.
- **Inputs and product.** Name reachable files, exact subjects when frozen, the
  expected output, its consumer, and a checkable completion condition. Include
  necessary data and environment requirements. A path in the parent's private
  scratch is not a child input unless the child can read it.
- **Resources and contact.** Supply the whole-work allowance, time limits,
  reserves, permitted descendants, reporting route, and reasons to stop or
  escalate. Include evaluation, synthesis, integration, and closeout in the cost
  of delegated work. No node must infer a spending grant from an available slot.
  The reporting route is also where a worker sends a review-trigger notice;
  [[operations]] explains how the parent handles one.
- **Composition.** Name every kept optional module with the commission sentence
  that keeps it ([[children]]); a dropped module needs no reason. Name the
  consequential concern when CHALLENGE and RESOLVE are kept. The pair stays
  excluded unless the commission names such a concern on a load-bearing result,
  one about to be built upon or contested; a Surveyor or Lean commission
  likewise follows a named need, never a quota. The core already owns the
  ordinary product duties, so do not paste a replacement workflow into the
  commission. The parent composes before launch or changes a deployed chain at a
  fully stopped boundary, under [[templates]].

An acceptance condition tests the mathematical question or usable artifact; it
does not reward a count of pages, claims, or audits. A bounded experiment can
complete with a precise negative result. Sustained work may continue through
many iterations without minting a claim in each. Revisit the commission when the
target or required resources materially change.

Read the selected [station's input contract](../stations/README.md) and keep
filled values in ignored `tmp/` or private external storage. Reusable examples
are inert. The ordinary input is a top-level TOML string:

```toml
commission = '''
The actual authorized problem, inputs, boundaries, resources, and completion
condition go here. This example authorizes nothing.
'''
```

The sole required template value is `commission`; the surveyor's `pin` comes
from `--pin`. Include specialized terms, such as an independent
[[verification|surveyor]]'s subject and allowed read set, in that prose. Under a
campaign the prose also carries the share of the machine's memory set aside for
the tree, in GiB, copied from the parent's commission; the share check reads it
before a child launch ([[captain]] "Lean and memory"). Apply engine controls
such as `--pin`, isolation flags, and resource caps through their actual CLI or
configuration fields as well.

### Prepare the review extraction

The commissioner, or a preparer distinct from the reviewer, builds the
extraction the reviewer will read, at the pinned revision, to the cut the
neutral standard sets ([assignment item 3](../../docs/verification.md)). Read
each subject file with `git show COMMIT:PATH` and copy into the extraction: the
`statement:` field with its Conventions and Scope paragraphs; the proof page;
the evidence tree without `evidence/verify/` and without any evidence-index
sentence that recounts an earlier review; each premise's `statement:` field and
its row from `wiki/standing.md` at the pin. Leave out the card's Standing,
Status, History and Roadmap text, its front-matter `status:` and `tier:`, and
every other page. For a lead page, copy its body and its evidence tree without
`evidence/verify/`, and leave out its front-matter `status:` or lead metadata
(`research_state`, `review_status`, `last_reviewed`), its Current assessment or
Current review section, and its standing and review-report sentences. For a
second cycle add the prior cycle's attack routes, which assignment item 7 names,
and nothing else from the prior report. Mark every omission with one uniform
marker (for example `[cut]`) that names neither the removed words nor their
subject; a marker that names what it removed is a leak. Record the pin, the
paths and the marker in a manifest beside the extraction. The pin is private run
state: an extraction filed with the record keeps a manifest naming only the
paths, the date the subject was frozen and the marker. The reviewer's prompt
names only the extraction and the allowed sources; it never names a rulings
file, the card or the page. Have a second context check the extraction against
the cut before launch; the checker reads the manifest, not the card.

## Compose the chain

Every station keeps its core steps; each optional module has a keep-when test
answered from the commission alone and an exact exclusion flag. A parent
composing a child reads [[children]] first; this section owns the procedure and
the flags. The procedure:

1. Choose the station by its product with [[stations]].
2. Start from PREPARE, the main step (ATTACK in crew, surveyor and admiral,
   EXPLORE in scout, WORK in engineer and shipwright, EXTRACT in librarian),
   COMMIT in admiral, scout, crew, surveyor, shipwright, and engineer; admiral
   also keeps MANAGE as core. The main step owns their full ordinary product,
   including construction, interpretation, required fidelity and execution
   checks, and reporting. Librarian instead keeps PREPARE, INVENTORY, EXTRACT,
   INTEGRATE, COMMIT. Surveyor and librarian have no optional modules; librarian
   also has no delegation.
3. For each optional module of that station in the table below, answer its
   keep-when test. Append the module's `--exclude=` flag for every module
   dropped; a kept module needs no flag. The default for every optional module
   is out; a module is kept only when its test is answered yes by a sentence of
   the commission, recorded in the Composition bullet. Keep CHALLENGE and
   RESOLVE together or exclude both; no other module alone requires RESOLVE.
   MANAGE is kept when children exist, are permitted by the launch grant, or
   returns are pending; where MANAGE is optional, MANAGE kept requires INTEGRATE
   kept, and a positive child grant with MANAGE excluded is an error on every
   mixed station.
4. Set `--set 'work_timeout="..."'` when the 6h default ceiling on the main
   step, INTEGRATE, RESOLVE, crew's ADVANCE, and librarian's INVENTORY and
   EXTRACT is wrong for the commission. The node `step_timeout` defaults to 2h;
   the actual `--step-timeout` override bounds the other steps, MANAGE among
   them: it runs at the node step ceiling, not `work_timeout`.
5. For a bounded node, add `--effort=high`; it lowers unpinned Astra steps and
   leaves the pinned Claude steps alone. Every librarian step explicitly pins
   high, so a max or high node effort leaves those steps at high. Keep librarian
   on Codex/Astra. Never pass `--agent` to a mixed station, and use `--model`
   only for an Astra variant. The whole-node Fable surveyor in [[verification]]
   is the one exception.
6. Render without starting, then check the deployed `steps/` inventory against
   the composition and run `fractal node diff`.

| Module    | Station    | Step file               | Keep when                                                                                       | Exclude                           |
| --------- | ---------- | ----------------------- | ----------------------------------------------------------------------------------------------- | --------------------------------- |
| PLAN      | admiral    | `steps/01-PLAN.md`      | the next useful move is not already clear                                                       | `--exclude=steps/01-PLAN.md`      |
| MANAGE    | admiral    | `steps/03-MANAGE.md`    | always (core)                                                                                   | (none)                            |
| INTEGRATE | admiral    | `steps/04-INTEGRATE.md` | children exist, are permitted, or returns are pending                                           | `--exclude=steps/04-INTEGRATE.md` |
| CHALLENGE | admiral    | `steps/05-CHALLENGE.md` | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/05-CHALLENGE.md` |
| RESOLVE   | admiral    | `steps/06-RESOLVE.md`   | CHALLENGE is kept for that concern                                                              | `--exclude=steps/06-RESOLVE.md`   |
| PLAN      | scout      | `steps/01-PLAN.md`      | the next useful move is not already clear                                                       | `--exclude=steps/01-PLAN.md`      |
| MANAGE    | scout      | `steps/03-MANAGE.md`    | children exist, are permitted by the launch grant, or returns are pending                       | `--exclude=steps/03-MANAGE.md`    |
| INTEGRATE | scout      | `steps/04-INTEGRATE.md` | children exist, are permitted, or returns are pending                                           | `--exclude=steps/04-INTEGRATE.md` |
| CHALLENGE | scout      | `steps/05-CHALLENGE.md` | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/05-CHALLENGE.md` |
| RESOLVE   | scout      | `steps/06-RESOLVE.md`   | CHALLENGE is kept for that concern                                                              | `--exclude=steps/06-RESOLVE.md`   |
| PLAN      | crew       | `steps/01-PLAN.md`      | the next useful move is not already clear                                                       | `--exclude=steps/01-PLAN.md`      |
| ADVANCE   | crew       | `steps/02-ADVANCE.md`   | an Opus 5.5 construction or derivation could open the route                                     | `--exclude=steps/02-ADVANCE.md`   |
| MANAGE    | crew       | `steps/04-MANAGE.md`    | children exist, are permitted by the launch grant, or returns are pending                       | `--exclude=steps/04-MANAGE.md`    |
| INTEGRATE | crew       | `steps/05-INTEGRATE.md` | children exist, are permitted, or returns are pending                                           | `--exclude=steps/05-INTEGRATE.md` |
| CHALLENGE | crew       | `steps/06-CHALLENGE.md` | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/06-CHALLENGE.md` |
| RESOLVE   | crew       | `steps/07-RESOLVE.md`   | CHALLENGE is kept for that concern                                                              | `--exclude=steps/07-RESOLVE.md`   |
| PLAN      | shipwright | `steps/01-PLAN.md`      | the next useful move is not already clear                                                       | `--exclude=steps/01-PLAN.md`      |
| MANAGE    | shipwright | `steps/03-MANAGE.md`    | children exist, are permitted by the launch grant, or returns are pending                       | `--exclude=steps/03-MANAGE.md`    |
| INTEGRATE | shipwright | `steps/04-INTEGRATE.md` | children exist, are permitted, or returns are pending                                           | `--exclude=steps/04-INTEGRATE.md` |
| CHALLENGE | shipwright | `steps/05-CHALLENGE.md` | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/05-CHALLENGE.md` |
| RESOLVE   | shipwright | `steps/06-RESOLVE.md`   | CHALLENGE is kept for that concern                                                              | `--exclude=steps/06-RESOLVE.md`   |
| PLAN      | engineer   | `steps/01-PLAN.md`      | the next useful move is not already clear                                                       | `--exclude=steps/01-PLAN.md`      |
| MANAGE    | engineer   | `steps/03-MANAGE.md`    | children exist, are permitted by the launch grant, or returns are pending                       | `--exclude=steps/03-MANAGE.md`    |
| INTEGRATE | engineer   | `steps/04-INTEGRATE.md` | children exist, are permitted, or returns are pending                                           | `--exclude=steps/04-INTEGRATE.md` |
| CHALLENGE | engineer   | `steps/05-CHALLENGE.md` | the commission names a consequential concern on a load-bearing result worth another perspective | `--exclude=steps/05-CHALLENGE.md` |
| RESOLVE   | engineer   | `steps/06-RESOLVE.md`   | CHALLENGE is kept for that concern                                                              | `--exclude=steps/06-RESOLVE.md`   |

The postures behind the tests are in [[stations]]. PLAN is kept when the
commission leaves the next useful move open and names the question the advice
must answer; a commission that states the move drops it. Crew's ADVANCE needs
its own construction reason and may stand without PLAN or RESOLVE. CHALLENGE and
RESOLVE form a pair for a named consequential concern on a load-bearing result,
bought when that result is about to be built upon or contested and excluded
otherwise, so a node attacks first and keeps its standing truthful in the
meantime; the main step consumes PLAN's advice and any ADVANCE result and
performs all mandatory product duties when the pair is absent. Engineer's WORK
normally performs the promised execution. For a preproduction concern, WORK
supplies a reviewable instrument and bounded checks, and RESOLVE owns the
deferred full authorized execution once warranted; for an output-dependent
concern, WORK executes first.

[[children]] owns how a parent composes each child's step set for its function.
The station validator refuses a documented recipe that keeps MANAGE or INTEGRATE
without a child grant, and any selection that grants children to a one-iteration
node. To explore several ideas at once, the parent names one idea per child: the
inputs are the idea and its reachable record, the product is a short written
account of what the idea gives, its evidence, and the next discriminating
question, and that account is the acceptance test, not a landing. MANAGE
launches one child per idea for a single iteration (`--max-iters=1`) with a
small `--max-cost`, disjoint products, and a small cap on their number; each
such leaf keeps only PREPARE, the main step, and COMMIT and ends by design, so
MANAGE's disposition for it is ended by design, account taken, never a re-arm;
INTEGRATE takes the accounts and the parent chooses the route. Stopping a
running child is discouraged: the child's cap and step timeout already bound it,
and a mid-flight stop returns nothing. When a parent stops a child within its
authority, it records the reason and the discarded spend.

In the mixed stations, MANAGE follows the main step at the node ceiling and owns
the children's commissions, launch, census, supervision, and dispositions, and
INTEGRATE follows MANAGE at the work ceiling and owns composition and affected
checks of its eligible returns, including invalidated production execution.
[[operations]] owns INTEGRATE's start-of-step selection, empty-window behavior,
and late-return disposition. PREPARE may take in already-settled committed child
returns under the same procedure. A later child grant invalidates a composition
without MANAGE and INTEGRATE. Librarian's core INTEGRATE follows EXTRACT and
always owns source integration and candidate preparation; it cannot be dropped
for an empty child-return window. COMMIT freezes the final checked candidate.

Each station README turns common commission shapes into named recipes with
complete literal exclusion lists and, when needed, actual child resource flags.
A composition outside those recipes still works because the core owns the
ordinary duties; check the optional dependencies before deployment. Excluding a
step does not erase an unresolved finding it raised in an earlier iteration. At
the 6h work and 2h node defaults, each PREPARE/main step/COMMIT core sums to
10h, and admiral's core with MANAGE to 12h. Full admiral, scout, engineer, and
shipwright chains sum to 28h, crew to 34h, and surveyor to 10h. Librarian's
five-step core sums to 22h: INVENTORY, EXTRACT, and INTEGRATE at 6h, and PREPARE
and COMMIT at 2h. These are possible sums, not expected runtimes; run and
iteration limits still cap every step.

## Librarian fidelity handoff

A librarian commission names the source scope, reachable primary texts and
existing records, permitted acquisition and any public-release scope, intended
corpus uses, authored surfaces, and completion condition. Follow the
[library holding policy](../../library/_index.md) and
[corpus read-status rules](../../docs/anatomy.md#library-cards). Acquisition is
part of INVENTORY and stays within that authority. Missing or inaccessible
primary text is a named limitation; a catalog entry alone does not establish
held full text. Holding a copy, including a private or purchased copy, adds no
statement or proof verification credit. A Git LFS pointer is not held primary
text: inventory its object identity and missing bytes, and hydrate only the
commissioned objects under actual acquisition and network authority. The
librarian setup checks local LFS availability but fetches no source object.

The five core steps produce one reviewable extraction candidate. Preserve exact
source identity, edition or version, provenance and source bytes under the
library holding policy; check provenance-grade locations against the source's
page images. Keep original result labels and one canonical page per extracted
result. Read status names the statements actually inspected and their depth;
`claims checked` does not mean `proof verified`. INTEGRATE reconciles source
digests, canonical results, consuming links, and prospective applications,
performs author checks, and prepares the handoff. COMMIT freezes the candidate
and its required primary inputs for the parent after final checks and any hook
rewrites. Operational manifests and handoff records stay private; retained
source and mathematical evidence must be reconstructible from the corpus.

Before accepting that candidate as a fidelity-checked extraction, the parent
commissions the existing Surveyor separately on Codex/Astra at max, using
[[verification]]'s frozen-subject, fresh-context, blind, sealed, and exact-read
boundaries. The commission asks whether the extracted statements, hypotheses,
quantifiers, constants, conventions, locations, and claimed read coverage match
the identified primary source. It also includes any candidate application text
whose presentation could imply stronger source support. This is a focused
statement-fidelity pass with explicit limits, not a whole-proof or tier audit.
It is a separate isolated assignment, never a named step in the librarian's
authoring loop; a detached step alone would not establish independence. Before
dispatch, name the repository-relative durable home of each independent
source-fidelity record and the exact subjects and necessary inputs it will
retain; an operational handoff path is not the corpus evidence citation.

The parent reads the report and commissions bounded author repair for concrete
findings. Recheck changed claim-bearing material against a newly frozen
candidate under an explicit scope and the applicable independence rules; an
earlier report does not cover later corrections. If an explicitly commissioned
follow-up reads the prior findings, disclose that exposure and limit its
standing accordingly. The parent then reconciles the findings with the actual
intake bytes, retains each independent source-fidelity record and its exact
subject in the named durable home, and links that record from the source
digest's or result page's read status with its actual scope, version, and
limitations. It then runs the normal destination checks. Remaining disputes or
unavailable inputs stay explicit rather than inheriting checked status. This
acceptance contract grants no tier, full-proof verification, or automatic audit
trigger for ordinary reuse. Fable is reserved for a parent commission on a
concrete unresolved dispute; librarian has no Fable step and never delegates its
review.

## Check the environment

Use the dependencies and repository checks in [AGENTS](../../AGENTS.md). Install
a Fractal release or development checkout that supports this repository's Jinja
station contract. Check the executable actually invoked, its package location,
and the command interface before the first launch:

```sh
command -v fractal
/path/to/accepted-fractal-python -c 'import fractal; print(fractal.__file__)'
fractal node init --help
fractal node reseed --help
fractal node merge --help
```

Replace `/path/to/accepted-fractal-python` with the interpreter serving the
accepted Fractal executable. Resolve a shim or differing environment before
trusting the result. Fractal's environment is separate from the Collatz project:
the repository's uv environment does not install Fractal. The required init
interface includes `--template`, `--values`, `--set`, `--exclude`, and `--pin`;
independent review also uses `--blind` and `--sealed`. The merge interface must
support the explicit `--validate` script used in [[runtime]] to gate the actual
destination before committing. A version string alone does not establish
compatibility. For an editable installation, record its revision and dirty state
privately. Recheck provenance after environment changes.

Prepare each target checkout from its own root before any manual gate, first
hook, or merge validation:

```sh
uv sync --group test --group lint --group type
```

The root `pyproject.toml` and `uv.lock` own this `.venv`; default groups are
empty, so bare `uv sync` is insufficient. Do not clone `.venv` between
worktrees. Station `setup.sh` checks host `uv`, `git`, `lake`, and every agent
named by a deployed step, then runs that sync. A retained pinned Claude module
requires `claude` on `PATH`. Lint and validation consume the prepared
environment with `uv run --no-sync`; they never install dependencies or fall
back to a global `tools` command. The Python package remains `tools`,
distribution `collatz-tools`, and its console command is `collatz`. The native
gate checks `wiki/`, `library/`, `docs/`, and `campaign/guides/`; station lint
and validation run it without separate campaign guide checks.

Invoke the scripts from the actual target worktree. They resolve that Git root,
clear `VIRTUAL_ENV`, `UV_PROJECT`, `UV_PROJECT_ENVIRONMENT`, `UV_WORKING_DIR`,
and `UV_NO_PROJECT`, and set `PYTHONPATH` to exactly the root before invoking
uv. This removes inherited project selection and inherited `PYTHONPATH` entries
that could shadow the `tools` package or a standard-library module such as
`typing`. Authentication and native runtime variables remain unchanged. Native
launchers can restore a common repository's environment after an operator
sanitizes it, so setup, lint, and validation each enforce this at their own uv
boundary; `test.sh` delegates to lint.

Apply the same target-root selection to manual and model-issued project
commands. Do not pass `--active` or flags selecting another project, directory,
interpreter, or isolated environment. Confirm `sys.prefix` names the target's
`.venv`, `tools.__file__` resolves to its `tools/__init__.py`, and `typing`
comes from the standard library. Check the actual launch path: changing cwd or
passing a synthetic environment test alone does not establish correct native
inheritance. Mathematical checks, including frozen extractions, must import
their commissioned tree rather than another checkout.

Use `uv run --no-sync wiki` for `config`, `update`, and `lint`, with the
appropriate `--path` from the target project root, as in
[AGENTS](../../AGENTS.md). Fractal's own bare `wiki` subprocess is a separate
accepted-runtime dependency: inspect that executable, its version and trust
behavior too. Run the station deployment validator with the accepted Fractal
Python, not the Collatz project's `uv run`; [[readiness]] specifies the checks.

Before a new campaign, run the baseline full battery with
`bash campaign/stations/STATION/scripts/validate.sh` for any station
(`uv run --no-sync collatz gate --path . --lean --strict`; the seven copies are
identical). Inspect failures instead of sending each child to rediscover them. A
gate that did no required work is not a successful baseline.

Lean cache preparation is separate from Python setup. Any validation requiring
Lean, including an initial commit without a matching validated-tree receipt,
needs a prepared compiled cache. Set `clone_dirs=lean/.lake` on the root node
once (below) so new worktrees receive a copy-on-write cache clone; do not add
`.venv`. Setup warns when the cache is cold, while admiral and shipwright fetch
it. In-place gates never fetch the cache: they fail before building from a
source-only dependency checkout. The Lean leg runs the full build, axiom audit,
and self-test stamp check. A matching validated-tree receipt permits the node's
conditional Lean skip; parent validation always runs the full leg. The
validated-tree receipt is a gate convenience and never an acceptance record; a
tier-2 warrant is bound to the Lean tree that its dated non-author clean gate
checked and carries forward over later changes to the Lean build inputs while
the ordinary gate passes and the claim's statement is unchanged in meaning
(`docs/verification.md`).

Inspect every retained step's effective agent, provider, model, effort, context,
instructions, tools, and configuration. Astra owns the main step, MANAGE,
INTEGRATE, and RESOLVE from the node preset; PLAN pins Fable
(`claude-fable-5-1`) at `max`, and crew ADVANCE and the research CHALLENGE pin
Opus 5.5 (`claude-opus-5-5`) at `max`, in their frontmatter, and each pinned
step keeps its route when the node model or effort is overridden. The pinned
Claude steps share one Claude session within the iteration, with the model set
per step; Astra uses a separate Codex session. The main step runs as Astra in a
fresh thread in the five mixed stations and hands forward through the checkpoint
rewrite and the artifacts; shipwright and engineer CHALLENGE run as Astra in a
fresh thread; the surveyor runs every step on the node route. Librarian keeps
all five steps in the continuous Codex session with explicit high effort; its
separate Surveyor fidelity pass uses the max node route. Validate the deployed
inventory rather than inferring this from a station name.

Stations use native harness instructions plus the explicit reading named in
their charters. Check that each agent can read the applicable documents from its
own worktree, within any frozen read set. For a surveyor, inspect its
commissioned instruction and environment revisions separately from the frozen
mathematical subject pin. Its allowed reads, isolation, permitted hooks, and
private handoff take precedence over generic preparation, message intake,
synchronization, or broad gates. Inspect each agent's deployed settings and
applicable worktree/user settings; configuring Codex does not configure Claude,
and the Claude settings file carries no model pin. Follow [[templates]] when
moving away from a custom base: a resumed session can retain its previous
instructions. Confirm that both pinned Claude routes, `claude-fable-5-1` at
`max` on PLAN and `claude-opus-5-5` at `max` on ADVANCE and CHALLENGE, are
authenticated and served in the actual launch environment, and inspect available
served-model evidence before attributing work to either model. Successful source
rendering and Astra startup do not establish Claude availability: the loop's
startup provider preflight covers the node's default route, not every step
override. Use only an authorized bounded availability check; repair or drop an
unavailable pinned Claude module before launch, and apply [[operations]] if it
fails live.

## Render and launch one leaf

These commands are a recipe, not an executable commission. Replace `TASK`,
`CAP`, `ITERATIONS`, `RUN_LIMIT`, `STEP_LIMIT`, and `RESERVE` with the
authorized name and limits. Use the fully qualified branch returned by init
wherever `NODE` appears. The station source must already be committed on the
fork branch; append `@REF` to the template path to select another committed
source explicitly.

From the intended campaign checkout, initialize Fractal if needed, latch local
operation, and warm the Lean cache for future node worktrees before creating
children:

```sh
fractal init --agent codex
fractal node config set local=true clone_dirs=lean/.lake
fractal node config get local
fractal track
fractal commit "initialize campaign setup" --init
```

Inspect an existing setup before changing it. During authorized Fractal work,
commit the inspected setup, seed, configuration, and generated scaffold under
[[runtime]] before children fork; retain its narrow runtime exclusions. Local
mode keeps node commits private and is inherited by children. This baseline
commit is not publication authority. Then render the assignment without starting
it. The exclusions below compose a core-steps crew for a bounded repair whose
next move is clear, with no children and no named inference to test; a different
commission keeps different modules, and the `--set` and `--effort` lines go when
the defaults fit:

```sh
fractal node init TASK \
  --template=campaign/stations/crew \
  --values=tmp/commission.toml \
  --exclude=steps/01-PLAN.md --exclude=steps/02-ADVANCE.md \
  --exclude=steps/04-MANAGE.md --exclude=steps/05-INTEGRATE.md \
  --exclude=steps/06-CHALLENGE.md --exclude=steps/07-RESOLVE.md \
  --set 'work_timeout="4h"' --effort=high \
  --local \
  --max-cost=CAP --reserve-budget=RESERVE \
  --max-iters=ITERATIONS --timeout=RUN_LIMIT --step-timeout=STEP_LIMIT \
  --max-depth=0 --max-children=0 --max-descendants=0
```

No recipe passes `--scope`. A campaign node is unbounded, so the engine's scope
check at `fractal commit` and at the landing's merge admits every path, an
admiral's paper folders under `library/` included, and the write scope binds as
commission prose alone. A launch that set `--scope` would need `library` and
`wiki` among its roots for an admiral's papers and could admit no
`.gitattributes` path line, so the campaign sets none.

Use fresh init for a source step inventory change or renumbering: reseed can
leave obsolete same-width filenames alongside the new chain. Prefer a new node
for a new role or materially different contract too. For a compatible
stopped-node refresh, follow [[templates]] and inspect its entire deployed
inventory: reseed does not delete obsolete extra steps, and a recorded selection
can omit a required new producer. Preserve predecessor returns and unfinished
obligations before changing the operating chain.

Choose time limits that permit the planned mathematical work and its checks. The
substantive steps carry the template's `work_timeout` ceiling, which replaces
`STEP_LIMIT` for those steps; `STEP_LIMIT` bounds the other steps, and the run
and iteration deadlines cap every step, so the tightest applicable deadline
wins. A node's spend cap and a generous step ceiling bound cost and hangs; no
deadline inside a mathematical computation, and a step finishes when its work is
done. A step that reaches its ceiling fails: the iteration's remaining steps do
not run, the loop force-saves, and the next iteration can start from the
checkpoint. Timeouts are not retried. Price reserve from actual filing and
integration work, including unfinished useful results. Each launch arms a
per-run cost cap; authorized campaign totals and restart accounting remain
private responsibilities of the parent.

Fewer, longer steps give fewer between-step cost checks. Size `--max-step-cost`
and the total allowance for each substantive interval, including intake and
delivery. A time ceiling is not a spending guarantee, and Codex's retrospective
estimates do not enforce a hard in-call billing ceiling.

Fractal's run total already includes its descendant runs; count their spend
once. Codex costs are token-price estimates, and an invocation can overshoot the
remaining cap before its usage settles. Each step draws on the iteration's live
cost headroom in turn, so the Fable PLAN and Opus 5.5 ADVANCE steps spend before
the Astra ATTACK step; Claude steps stop at a hard per-step cap while Codex
spend can overshoot. Size `--max-iter-cost` for the whole chain rather than
reserving a share for Astra. Startup model-acceptance probes run outside the
step ledger, so include them separately in campaign accounting, including
repeated probes. Leave headroom for delayed usage and those extra costs. Resolve
warnings about unpriced steps before relying on the displayed balance: their
unknown costs are excluded from its sum. Distinguish these estimates from actual
provider billing.

Use init's returned locations to inspect the node's `NODE.md`, `config.json`,
`_template.toml`, complete `steps/` inventory, scripts, and agent instructions.
Check the task against the user instruction, every input's reachability, actual
caps and locality, required repository reading (the specific pages, sections,
and sources the child must read, named under [[research]] "Reading", never a
page count), and the final product expected by the consumer. Reading material
comes from the child's repository, which can differ from a template selected
with `@REF`; inspect both source revisions and confirm that the effective agent
config retains native instructions. Run the station's real preflight and
inspect:

```sh
fractal node diff NODE
```

Exit 0 means the recorded template outputs match, 1 means drift, and 2 means a
command error. Diff does not judge mission meaning, unexpected extra files, or
changes to referenced repository guidance. Do not launch with unresolved scope
conflicts, omitted inputs, an unavailable required skill, or gates that silently
skip commissioned work. A full check is not implemented as `quick || full`: a
successful quick run would skip the full one. Before `fractal node start`, the
parent runs the chain check on the rendered node,
`python3 campaign/scripts/ops/chain_check.py .worktrees/<node>/.fractal/<node>`,
which prints the retained chain with each step's route and ceiling and refuses
(exit 7) a composition that breaks a station rule.

Before every paid launch, including a continuation, read the host and record the
reading: at least 40 GiB of memory available (`hw.memsize` minus the memory
programs use, as Activity Monitor counts Memory Used: `vm_stat`'s anonymous
pages minus the purgeable ones, plus the wired pages, plus the pages occupied by
the compressor, times the page size; the file cache counts as available), no
swap-outs during the reading's 30-second window and at most 1 GiB of swap in use
(`vm_stat` Swapouts sampled at both ends of the window, `sysctl vm.swapusage`),
no `lean` or `lake` process (`pgrep -x lean`, `pgrep -x lake`, counted with
`wc -l`; this `pgrep` has no `-c`), fewer than 1,000 processes in all
(`ps -e | wc -l`), and fewer than 50 Python interpreters
(`pgrep -x 'python3(\.[0-9]+)?'`). A reading past any threshold refuses the
launch until its cause is found. Before a child launch, run
`bash campaign/scripts/ops/share_check.sh <share GiB>` from the launching
worktree, the share being the figure the commission carries: it sums the
footprint of every process under the clone's `.worktrees/` and refuses the
launch (exit 1) when that total plus 4 GiB exceeds the share minus 16 GiB,
keeping one Lean turn free, so a full tree never trips the stop when a build
starts ([[captain]] "Lean and memory"); launch only when it passes. While a paid
node runs, no Lean build outside the node starts anywhere on the host, in any
checkout or clone, except a merge validation under the one-compile rule of
[[captain]] "Lean and memory"; the node's own commit hooks run the capped gate
(`lean/README.md`).

With supervision ready, start and observe the node:

```sh
fractal node start NODE
fractal node status NODE
fractal node list --all --json
```

For a headless launch, replace the start line with
`fractal node start NODE --headless`. This runs in a detached process group
without tmux; `--tmux` explicitly selects tmux instead.

For `start`, including `start --continue`, selection is: explicit flag, then
`FRACTAL_HEADLESS`, then the node's recorded backend (tmux initially). Without a
flag, the variable accepts only `true` (headless) or `false` (tmux),
case-insensitively; other values refuse the launch. Successful launches record
the choice: unsetting the variable does not reset a headless node to tmux.
Fractal exports the running node's backend to its agent seats, so child starts
inherit it unless overridden. `fractal node resume NODE` uses each paused node's
recorded backend, not the caller's environment.

A headless launch reports its `headless.log` path. Follow that file with
`tail -f`; it appends across launches. `fractal node attach NODE` cannot attach
to a headless node.

Confirm the actual process and first useful work, not only an active row. Follow
[[operations]] through interruption, review, finish, and integration. Successful
rendering is a preflight result; it is not evidence that a research run
occurred.

## Add a small fleet only when useful

Split work into necessary components, alternative routes, or narrow probes. Give
siblings disjoint authored surfaces and identify who reconciles shared
mathematics. A parent remains responsible for the target, child supervision, and
the integrated argument. It does not merely relay the mission downward.

The default leaf has no descendant allowance. Librarian remains a leaf with no
delegation; its parent commissions and supervises the separate fidelity pass.
For the other author stations, a parent may explicitly grant bounded autonomous
probes, with their questions, allowances, output homes, and intake owner; the
parent then keeps MANAGE and INTEGRATE. Compose each child by [[children]]: the
return sentence first, no optional module without its keeping sentence, and the
exploration child as the normal way to run several ideas at once. Reserve enough
capacity to read and integrate returns before launching the next wave. A child
that supplies an artifact its parent never reads has not completed useful
delegation. Scout scope can end after a useful survey; every manager need not
maintain a permanent scout.

Coordinate new claim IDs with maintainers before parallel allocation. Generated
ledgers and wiki navigation are regenerated from merged sources. A frozen
surveyor follows [[verification]] instead of ordinary parent synchronization.
Test a newly changed launch environment on one authorized assignment before
widening it; a documentation change alone does not authorize a paid canary.
