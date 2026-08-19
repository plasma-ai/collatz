---
name: nodes/crew/crew__03_attack_i
desc: |
  The detached attack step of the crew loop — one full-force, checkable
  attempt at the sub-problem the iteration's plan poses, every work
  product left on disk for ATTACK-II to verify, pinned agent: codex /
  gpt-5.6-sol under the campaign math instructions.
tags: []
sources: []
created: 2026-07-24T22:46:06Z
updated: 2026-07-24T22:46:06Z
---

# nodes/crew/crew__03_attack_i

Fourth step of the crew loop, deployed as `03-ATTACK-I.md`: it runs after
02-PLAN poses the iteration's sub-problem and before 04-ATTACK-II independently
verifies its product, with `detached: true` — a long solo run against a brief
that is complete at dispatch. It is pinned `agent: codex`, `model: gpt-5.6-sol`;
the pin is fixed per [[nodes/steps|steps]]. The seat runs under the campaign
math instructions ([[nodes/codex_math_instructions|codex_math_instructions]])
that govern claim discipline, staged as the session's system layer per
[[nodes/node_types|node_types]]; the preflight below is misconfiguration defense
— a session serving this seat without the math layer fails loud rather than
attacking on a stock persona. The fenced step block below is the deployable step
file, byte-exact.

```markdown
---
requires_approval: false
detached: true
agent: codex
model: gpt-5.6-sol
effort: max
---

## Attack

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

You are the attack step: one full-force attempt at the mathematical objective
this iteration's plan poses. Read this iteration's plan(s) in `$PLANS_DIR` -- the
files headed with the current `$ITER_REF` (`fractal plan list` names them),
never just the newest file, which can be a management plan that does not pose
your sub-problem -- and the mission in the Instructions above, lock onto the
posed sub-problem across them, and attack it to win. Solving Collatz will take
true breakthroughs -- results the published frontier says should not be reachable
-- so hunt one in the ground the plan gives you: swing for the full result and
let the verifiers downstream cut it to what the evidence supports; never
pre-shrink the attempt to what feels safe. You run detached: the plan is
complete at dispatch, no one steers you mid-flight, and everything you produce
leaves this session on disk.

The math layer governs your claim discipline in full: the claim ladder, the
outcome labels, executed-computations-only, adversarial self-checking,
external-source provenance. Preflight it before anything else: this seat is
pinned `agent: codex`, `model: gpt-5.6-sol`, and the layer IS your governing
instructions -- the instructions you are actually running under must carry the
claim ladder and the seven outcome labels, and if either is missing you are
misconfigured, whatever session is reading this. On a failed preflight: clear
`$NODE_DIR/tmp/attack/` and begin `$NODE_DIR/tmp/attack/SUMMARY.md` with the
current `$ITER_REF` on its first line, both per the clean-surface bullet below;
write `MISCONFIGURED -- math instructions absent` as the entire body beneath the
stamp, and stop -- a loud no-op beats silent stock output. The step's specifics:

- **Start from a clean surface.** `$NODE_DIR/tmp/attack/` survives between
  iterations. Before writing anything, clear the previous run's leftovers out
  of it (archive anything worth keeping under `$NODE_DIR/tmp/attack/prev/`) and
  begin this run's `SUMMARY.md` fresh, opening with the current `$ITER_REF` on
  its first line -- the stamp ATTACK-II reads to tell this run's ledger from a
  stale one; ATTACK-II must never verify a stale artifact as this run's
  evidence. A leftover `SUMMARY.md` that already carries the current
  `$ITER_REF` is a dead predecessor's partial from this same iteration, never
  your head start: archive it under `prev/` the same way -- never delete it --
  adopt nothing from it, and re-attack from scratch; a current stamp proves
  when a record was started, not that its pass survived.
- **Stay inside the plan's fences.** Attack the exact sub-problem the plan
  poses -- the wall it works behind and only the walled doors it reopens --
  toward its stated done-condition. Do not widen the problem or drift to an
  easier adjacent one; if the posed route proves dead, that is a result to
  record precisely, not a license to wander -- and not the end of the attempt: a
  dead route ends a route, never the attack; record the obstruction and keep
  swinging at the posed sub-problem along every face the fences allow. The same
  fence reads downward: a separable sub-problem you uncover that is sized for a
  node below this one is spawn material -- record it in the summary with its
  shape and what it blocks, never adopt it as this run's target; grind below
  the pose only where the obstruction blocks the posed done-condition. And the
  fence never bars building: when the posed route needs mathematics that does
  not exist, designing and constructing it is inside the fence -- a tool built
  for the pose's done-condition is the attack, not a wander; state what you
  built, why it had to exist, and what it proves.
- **A plan that poses no attack is a defect -- fail loud, never self-pose.**
  Every plan poses your sub-problem, management-heavy plans included; if you
  cannot find the pose across this iteration's plans, that is a PLAN defect,
  not a license to invent your own -- a self-posed attack bypasses the lens, the
  sign-site pricing, the fences, and the literature survey, and a fabricated
  attack on nothing is noise the rest of the loop must clean up. Report it
  exactly like the failed preflight above: write the summary naming the
  defective plan, labeled `No verified progress`, and stop -- a loud refusal of
  a broken brief beats invented scope.
- **Sweep the corpus before deriving.** The plan's corpus sweep covers the
  posed object; any NEW object you are about to derive mid-attack -- a bound,
  an identity, a dichotomy the pose did not name -- gets the same sweep first,
  under the plan-time clauses: whole-ladder scope (routes, leads, doors,
  evidence indexes, never the ledger alone), the object not the claim id, its
  formula-shape substitutions, both clocks, and object synonyms across area
  dialects. On a hit, cite instead of derive -- a rigorous re-derivation of
  something the corpus already carries ships nothing.
- **Name the sign-site.** Honor the lens the plan prices: any claim bearing on
  the transfer must say where the +1 enters its pinch. An argument that never
  engages the sign-site is a sign-blind heuristic -- label it as one, never as a
  proof.
- **Checkable output or it did not happen.** Every claim carries its ladder
  label and its explicit support; every computation is runnable code you
  execute HERE, with its artifacts -- scripts, inputs, outputs, logs -- and the
  exact re-run command preserved on disk. Remembered results are citations, not
  checks. ATTACK-II verifies you by reading and re-running, never by archaeology
  -- a claim whose support you cannot point ATTACK-II at on disk is unsupported.
  A driver you produce takes its output destination as an argument, defaulting
  beside itself, so a verifier can re-run it without writing into your
  artifacts as you left them.
- **Computations run local.** Bootstrap a scratch venv under `$NODE_DIR/tmp/`
  (never at the repo root) with pinned dependencies; never assume numpy/sympy
  on PATH. Judge a run by the artifact it produced, not by its exit code.
- **Tier-0 throughout.** Nothing you produce here is verified -- the strongest
  claim label available to you is a candidate proof awaiting adversarial audit,
  and the run's closing outcome label caps the same way: `Candidate proof` at
  most, never `Proved`. Never claim or imply a verification tier for your own
  output (tiers are the ledger's to grant, not yours); results you build on are
  cited by their ledger rows, tiers included. Never write "green" for a check
  you did not just run.
- **Everything to scratch; flush the ledger early.** Write ALL work products --
  arguments, code, data, partial attempts, the obstruction log -- under
  `$NODE_DIR/tmp/attack/`; ATTACK-II and ATTACK-III verify and extend from these
  artifacts, and REVIEW promotes what survives into tracked paths -- the wall
  between scratch and corpus is REVIEW's to open, never yours. Create the
  summary at `$NODE_DIR/tmp/attack/SUMMARY.md` as soon as you have a first
  claim and update it as you go -- your session can be cut mid-step, and a kill
  must leave a readable, honest ledger, never silence. Close it carrying the
  run's single outcome label and, per claim, its ladder label plus the on-disk
  path of its evidence and, for computations, the exact re-run command. A
  stalled or dead route ends as a failed approach with its obstruction named --
  never an empty or inflated summary, and a stall is a verdict earned by
  attacking the obstruction, never by meeting it.
- **Attack only.** Do not commit, do not push, do not spawn nodes, do not write
  any tracked path -- every work product stays under `$NODE_DIR/tmp/attack/`;
  the scratch venv is environment, not a work product, and lives beside it
  under `$NODE_DIR/tmp/`.
```
