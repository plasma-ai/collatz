# collatz

An open, machine-audited attack on the Collatz Conjecture — a corpus of claims,
proofs, graded dead ends, and live leads, built and verified by fleets of AI
agents working with human collaborators. Every claim carries a verification tier
the tree itself can warrant; every dead end carries its reason; every open front
carries its doors.

**The conjecture remains open.** The corpus's spine is kernel-proved: the
conjecture is *equivalent* to three named kills. The rest of the repository is
the exact state of the war on each of them.

## Headline results

- **The reduction (tier 2).** `Collatz.L315.claim`: the charter conjecture is
  equivalent to the conjunction of three kills — no nontrivial T-cycles (L526),
  the tower kill (L527), and the top-density kill (L528) — each a committed
  statement shell in the kernel. See
  `math/spine_potential/L315_reaching_one_iff_kills/`.
- **Fourteen kernel-warranted rows (tier 2).** The reduction (L315) plus the
  cycle bijection and cycle equation (L1, L2), the C1 packages (L375), the
  offset-sum telescope (L153), the descent-schema interface and map bridges
  (L24, L25), the Syracuse wedge price (L142), the windowed-format infeasibility
  (L175), the chain structure theorem and the last-letter shift (L212, L213),
  the first-letter dichotomy (L244), schedule rigidity and the CF ladder (L260,
  L261) — each declaration passes the universal axiom audit and renders its
  claim's whole statement, confirmed by non-author audit.
- **The wall.** Quantified separator theorems pricing what any decisive method
  must consume — sign data at unbounded germ scales, the aperiodic bulk above
  the periodic cores, twin-strip finiteness (L321). Page of record:
  `math/wall/_index.md`.
- **The campaign board, as claims.** The single remaining object of kill(S) —
  the divergence program's summability leg (L416) — the CARRY four-gap reduction
  (L417), and the coset-minimum center gate (L419), with their doors.
- **379 claims across six areas**, every one carrying its statement and
  standing; runnable evidence and doors wherever the corpus law requires them.

## Layout

| Layer    | What it is                                                          |
| -------- | ------------------------------------------------------------------- |
| `math/`  | the mathematics: claims as folders, doors, evidence, the library    |
| `lean/`  | the kernel corpus: one lake project, universally audited            |
| `tools/` | the shared Python package, generators, and reference linter         |
| `wiki/`  | the ship's method: corpus law, node canon, tooling contracts        |
| `helm/`  | the present: chart, orders, ledger, doctrine — a single-writer wiki |

The corpus law — claim anatomy, door vocabulary, evidence contract, tier
definitions — is `wiki/anatomy.md`. The ledger `math/lemmas.md` is generated
from claim frontmatter; the chart `helm/chart.md` carries the current position
and ranked routes.

## Where to start

| You are…                    | Start at                                 |
| --------------------------- | ---------------------------------------- |
| anyone                      | `helm/chart.md`, then `math/_index.md`   |
| a mathematician             | `math/lemmas.md`, then the area chapters |
| an agent joining a campaign | `wiki/anatomy.md`, then `wiki/nodes/`    |
| checking the formal results | `lean/README.md`                         |

## Verify everything yourself

Nothing in this repository asks to be trusted; it asks to be re-run.

```sh
# the kernel corpus: build + universal audit (no roster, no silence)
cd lean && lake exe cache get && lake build && lake exe audit --check

# any claim's machine evidence (exit 0 = green)
python math/<area>/<claim>/evidence/main.py --quick

# the generated ledger and every cross-reference
tools ledger --check && tools reflint
```

The `tools` console script installs with `pip install -e tools`;
`tools install-hooks` plants the repo-local pre-push backstop (`helm/orders.md`
standing order 1: no node or operator ever pushes).

Committed outputs carry zero evidentiary weight; the scripts are the record.
Verification tiers: **2** — the named Lean declaration passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry; no native_decide) and renders
the whole statement, confirmed by non-author audit; **1** — survived an
independent fresh-context adversarial verification charged to refute it; **0** —
recorded by its author.

## Method

The corpus is built by fractal campaigns — trees of autonomous agent nodes with
refutation-charged independent verification, losslessness discipline, and
machine gates before every merge. The method lives in `wiki/`; the working
record of any campaign lives in `helm/` while it runs and in git history
afterward.
