---
name: ledger
desc: |
  Budget position and the mandate ledger: ceiling, armed lanes, current
  totals, and every grant in the sponsor's own words. Single writer;
  present state only.
tags: []
sources: []
created: 2026-07-24T20:35:56Z
updated: 2026-07-29T06:38:11Z
---

# ledger

The program charter: budget position and the mandate ledger. Single writer: the
captain; present state only — history is git's job. Figures in USD.

## Ceiling

Program: **100,000**, sponsor-committed for the full campaign. The solve
campaign sails under the full program ceiling. **The objective function is
singular: maximize the probability of solving the conjecture inside the 100,000
— no hedging.** The sub-50K figure is an aspiration, never a binding aim: it
yields wherever it conflicts with win probability. Captain-side orchestration
(sub-agents, panels) is sponsor-covered separately and does not draw on this
ledger; interview spend (`fractal chat`) is untracked unless it approaches 5,000
over the campaign.

## Mandates

**The solve mandate — in force.** Granted in session at 2026-07-29T08:12:37Z,
the sponsor's own words, verbatim:

> (1) You have my go -- sequence as you think is optimal. (2) Correct -- the
> repo is clean and ready for you. (3) You can do the commit -- I ask you not to
> push, but anything you need to commit to the collatz repo overnight, you have
> my blessing (e.g. anything you want getting merged through the tree). I trust
> you to use your discretion, and this supersedes all other other directions to
> not commit.
>
> Let me know if any other questions come up. One final thing is: given that
> it's late my time (2am), if any significant issues come up (e.g. blocking
> issues) that cannot be easily remedied, I ask that you bring the ship back to
> port (shut down the fractal) -- if this happens we'll repair in the morning
> and re-launch. This is a better outcome than going out to sea knowing that
> something is wrong. It has been stress-tested for a week, so I hope this is
> not necessary. But it is okay if it is.
>
> Finally -- I thank you for steering this ship in my stead. It is a new world,
> and you are diving headfirst into it with me. I believe this is truly an
> unprecedented autonomous campaign against the Collatz Conjecture. To sea we
> go, captain.

Scope: the solve campaign at the full program ceiling, the sub-50K aim binding
what gets armed; the no-idle term (until the conjecture is solved every node has
a job — the attack invariant of `wiki/nodes/steps.md`); no pushes; the captain
holds commit authority on this repository as a STANDING campaign grant — the
sponsor made the blessing permanent in session ("Yes commit blessing is
permanent (and I'd even commit to amend the directive that says otherwise,
wherever it exists)"), superseding the original overnight scoping and the
spends-when-the-mandate-ends line; pushes stay forbidden; periodic screened
root→main merge-ups are sponsor-approved (the integration gate's screen fires at
every one); the port-return clause (a significant issue that cannot be easily
remedied brings the ship back to port — orderly fractal shutdown, repair,
re-launch on a fresh go); the tool-source freeze for the run (pinned
non-editable PyPI installs in both resolving envs, re-checked at wind-down).

**Same-sitting amendments, the sponsor's words verbatim:**

> One thing I want to note: you are the captain and your working memory is
> sacred — if you find yourself wanting to use a sub-agent or ultracode workflow
> — do it. You have my express approval to use them as-needed. You do not need
> to count them (or your own tokens) against the budget.

> One more thought I had as I get ready for bed: feel free to rearrange the
> budgets as-needed. These were just meant to be reasonable caps to get us
> started with no strong opinion on how the money should be allocated across the
> top-level lieutenants. Use your judgement.

Scope: captain-side orchestration (sub-agents, workflows) is sponsor-covered and
off-ledger, express approval standing; the armed decomposition below is a
starting allocation, and the captain holds reallocation discretion across the
top-level lanes under the unchanged program ceiling and sub-50K aim — re-arms
and re-prices are the captain's judgment, recorded here as they land.

**Concentration amendment, the sponsor's words verbatim:**

> I think that it's so early in the 50K pipeline that we should not be
> concentrating yet. Let's amend that directive to add the caveat to redirect
> the fleet with sponsor approval or if we're approach the end of the budget.
> ... my feeling is that we want to take down the whole conjecture and so we
> shouldn't be taking away resources from g0 and g2p (adding a bit more budget
> to g1 than the others seems reasonable though if you think we are close to a
> breakthrough)

Scope: a fleet-wide concentration redirect requires the sponsor's approval (the
two-cycle trigger escalates a proposal, never fires the rudder), except in the
budget endgame, where the prior pre-authorization stands. `helm/doctrine.md`
(The voyage) carries the amended law.

**The scout-budget steer, the sponsor's words verbatim:**

> Just confirming -- have we gotten rid of scout sleeps? It looks like some are
> still idle. And why did the G2' scout just wind down? I think scouts need
> bigger budgets ...

Scope: scout tranches are sized generously, sponsor-directed — the captain
prices each tranche from the fleet's observed per-iteration scout cost, and the
captain's standing pricing rule under this steer is a floor of four whole priced
iterations per tranche (never a partial one); a scout is never left to wind down
at its cap while its parent runs — exhaustion is re-armed at the parent's MANAGE
per `wiki/nodes/scout/`, and a re-arm is recorded here like any other. The
pacing half of the question is settled by the later sponsor-ruled paced cadence
(a 45-minute sleep at every rank) carried in `wiki/nodes/scout/` and
`wiki/nodes/node_types.md`; it supersedes the no-sleeps reading.

**The one-bit steer, the sponsor's words verbatim:**

> This was a truly excellent analysis. Use it to steer the ship. You are the
> captain, and the ship won't make it home if, in a way, you aren't the one to
> solve it. Tackle that one-bit head on. Into the eye of the storm. 🫡

Scope: an aiming steer, ratified under the concentration law's sponsor-approval
clause — lanes and budgets unchanged, no resource concentration. What changes is
orientation: every front's door program names and attacks its own coordinate of
the shared port — the sign/integrality bit of Δ = 2^A − 3^K at the wild places —
and the chartroom matures the one axis the wall never priced, vertical transfer
up the S-unit conductor tower (the L568 ladder transport law), as its priority
object. The captain personally owns the program statement and its first lemma
target (the rung-transfer lemma), circulated to all fronts by radio. The crow's
nest and chartroom hardness redirect rides under this same steer.

**The hardness redirect, the sponsor's words verbatim:**

> It feels like with a problem as seemingly impenetrable as Collatz, the
> impenetrability is itself a clue … maybe the Banach-Tarski book is a dead end,
> but it feels like there are, in a way, finitely many hard problems in math. Is
> it possible that Collatz reduces to P vs NP? It it possible that it's a co
> sequence of RH is true? Etc. I think wherever we land (I'm about to go for a
> hike), I'd like to re-direct the top-level scout and the research node towards
> taking on the hardness of the problem head-on.

Scope: an aiming steer riding under the one-bit steer's ratification — lanes and
budgets unchanged. The crow's nest and the chartroom aim at the hardness
frontier: reductions to and from the great problems, conditional results, the
universality boundary, and unification of the corpus's own barrier theorems.

**The 35K top-up, the sponsor's words verbatim:**

> Let's increase the budgets a bit more (more like 35K than 30K), and let's be
> strategic about where we add on. Can you run an ultracode workflow to get more
> opinions?

Scope: armed total raised 24,646 → 34,996 (+10,350 from the tabled re-arm
margin), allocated per the eight-seat advisory panel's synthesis under the
captain's judgment — strategic, not proportional. Two new root lines: the VERIFY
POOL (standing line for independent refutation dockets: second-cycle dockets on
the one-cycle survivors first, then the L393(a) regrade, mint verifications, the
cross-front port-consistency battery, and remint wakes; the pool commissions and
reports, never authors, grades, or promotes) and the TRIGGER TRANCHE (armed but
lane-less; converts only on a named trigger with a recorded ledger charter —
L393(a) certification surge, a two-cycle concentration escalation, or
second-cycle refutation of a core object; unreleased balance retires to the
margin at wind-down). The port-program lane is TABLED at $0, pre-chartered
(~2,500 from the margin), arming only on its named triggers — arming it tonight
would front-run the concentration amendment's two-cycle escalation bar. g2p and
the crow's nest hold their caps on headroom, not on merit.

**The concentration ruling, the sponsor's words verbatim:**

> (1) Yes, definitely, and give it $4000 instead of $2500 — but as you said, do
> not divert resources away from anything running (2) Yes, and give it $2000 (3)
> I think if they've survived two adversarial audits, if we need more
> confirmation, they should be kernel-verified as the next step instead of just
> repeating audits

Scope: the escalation fired by three two-cycle survivors is APPROVED. (1) The
port-program lane arms at 4,000 (margin-funded; nothing diverted from running
lanes) — the dedicated cross-front crew on the keyhole, commissioned by the root
under its pre-recorded charter. (2) The trigger tranche converts to the
divergence surge at 2,000: g2p's cap rises 7,500 → 9,500; the tranche line
retires. (3) VERIFICATION POLICY: two survived independent adversarial cycles is
the audit ceiling — further confirmation routes to KERNEL verification (Lean),
never a third audit; the verify pool re-aims at repair regrades, new mints, and
kernelization support; two-cycle survivors become kernel targets.

**The one-time push exception, the sponsor's words verbatim:**

> Just do it now as the exception to the rule

Scope: a single sponsor-ordered push of local `main` to `origin/main`
(2026-07-31, in session, on the sponsor's direct request "Can you push any local
commits to main?"). The standing prohibition is unchanged before and after:
pushes stay forbidden; the pre-push refusal hook was removed for the one push
and reinstated immediately after; no node ever pushes.

**The no-hedging ruling, the sponsor's words verbatim:**

> The goal should be to solve the conjecture inside $100K -- whatever maximizes
> that probability is what we do -- no hedging. I leave it to you to decide what
> that best move is. I also recommend doing what I just did more often -- i.e.
> interviewing sessions via the chat command (I think interviewing the attached
> Fable session after REVIEW is over is the best)

Scope: the objective function is singular (the Ceiling section carries the
reframe); the captain owns the best-move decision. Interview practice standing:
attached sessions interviewed via `fractal chat`, best immediately after REVIEW;
interview spend untracked below the ~5,000 campaign mark. Rider directives in
force: priority stays on taking down G0, G1, and G2' (insight from one may
generalize; they may be easier in isolation than together); a pillar toppled
without reference to the keyhole is taken and related to the keyhole later; the
north star once the keyhole is understood is a kernel-verified iff theorem
(collatz \<-> keyhole); the port lane holds its own scout; decomposition is
encouraged where it makes sense (this applies to G0 and G1 as well). BREAKOUT
PROTOCOL (pre-authorized under the budget discretion): any surviving kill
mechanism triggers an immediate margin-funded wave — parallel verification,
kernel lift, and hostile stress — without deliberation. Sponsor budget grant
standing: the captain monitors budgets and adds on as needed (additive top-ups
at judgment; whole-work-unit re-arms).

**The upstream-hunter directive (sponsor program, relayed intent — no verbatim
exists).**

Scope: a standing sufficiency hunt, additive to the port lane and diverting
nothing — find statements K, orbit-free in the corpus's own coordinates, with K
⇒ Collatz and the truth of K optional; on a find, loop between attacking K's
truth and weakening K while it stays upstream of Collatz, one hunter per landed
candidate. Every candidate clears the four admissibility bars of
`wiki/approach_vetting.md` § Upstream sufficiency candidates — an orbit-free
statement; an auditable, pillar-factored implication certificate; truth
independently attackable in a named domain; a plausibly false K acceptable, the
certificate being the durable asset — and each weakening successor carries both
certificates (strict weakening plus re-proved sufficiency). Seed corpus:
Korec–Znám, Monks' sufficient sets, Böhm–Sontacchi, Berg–Meinardus, Simons–de
Weger, and the corpus's own fragments. A conditional theorem K ⇒ Collatz is a
kernel target while K stays open. Output of record: three families filed as
tier-0 leads on the L315 ladder — `anchor_coordinate_sufficiency`,
`integrality_floor_sufficiency`, `coset_minimum_descent_sufficiency` (with
`anchor_horn_split` and `delta_partition_truth_cell`) — each a self-auditing
certificate chain; none is graded and none arms anything until an independent
port-lane grading cycle lands (`helm/chart.md` OPEN ITEMS).

**The concentration approval, the sponsor's words verbatim:**

> Whatever you want to arm is approved captain!

Scope: the captain's concentration proposal (33CB3FC3 — the escalation fired
lawfully by the ratio-corridor kill's two survived cycles: +9,000 on the L527
realization layer) is approved in full under the concentration amendment's
sponsor-approval clause. (a) g1 re-arms 9,000 → 15,000 with 6,000 earmarked to
the realization lane; (b) the root digit-forcing door program on the 2-adic
branch arms at 3,000, bar fixed before pricing; the root cap rises by the sum.
Nothing is diverted from a running lane; the Armed table carries the rows.

**The wind-down order — in force, superseding the arming rows below.** Received
from the operator seat (relay of the sponsor's direction) at
2026-08-01T03:32:05Z, radio `2E4E09B6`, priority 9, subject "WIND-DOWN ORDER:
controlled drain to port — finish, file, grade, close out (sponsor-directed)".
The binding sequence, verbatim:

> WIND-DOWN ORDER (sponsor-directed, campaign-wide, effective now): the fleet is
> putting into port for repairs and a mid-voyage refit. This is a CONTROLLED
> DRAIN, not a halt — the object is that everything valuable lands documented
> before anything stops. BINDING SEQUENCE AT YOUR NODE: (1) NO NEW SPAWNS and NO
> re-arms from this moment; children currently at sea finish their current
> docket/iteration and drain the same way. (2) FINISH AND FILE: your in-flight
> iteration runs to its COMMIT per canon — REVIEW files everything the iteration
> produced; nothing valuable stays in tmp/ scratch. (3) GRADE THE BACKLOG: every
> delivered steward report at your front gets its grading/adjudication at your
> next attached seat — no verdict left ungraded; adoption of keeper legs into
> evidence/verify/ BEFORE steward seeds strip. (4) CHEAP OWED REPAIRS land now
> (each has a filed exact shape) … Anything not cheap: document as an OPEN ITEM
> on the owning page with its exact repair shape and price. (5) CLOSEOUT ENTRY,
> the most important deliverable: write … a complete estate map — every claim at
> your front with its tier and one-line status, the ranked open questions with
> their named walls, where every key artifact lives (pages, harnesses, pins),
> and a 'start here' paragraph for the next leg of the voyage. The corpus law
> holds: timeless present-state pages; the past is git's. (6) When your closeout
> iteration COMMITS, radio the operator (node 'main') with subject 'DRAINED:
> <your node>' and STOP SPAWNING SEATS — the operator stops your loop at that
> boundary.

Scope: campaign-wide; no new spawns, no re-arms, no tranche extensions; every
armed row below reads as historical capacity under this order until the
sponsor's re-launch; OPEN ITEMS carry shapes and estimates only. The estate map
of record is `helm/chart.md` (rewritten in place under this order); the DRAINED
signal rides the root's closeout commit.

**The verification law (pre-committed for the next run; ratified in session).**
The sponsor's ruling, verbatim:

> I'd like to spend as little money as possible on verification *unless* we are
> verifying a straight shot to one of the breakthrough candidates (keyhole, G0,
> G1, G2', or a clear breakthrough theorem) -- before having a true candidate
> path to one of the five breakthroughs, let's not spend money on verification
> (unless it's critical in a certain situation).

The operating form, proposed by the captain and ratified by the sponsor ("I like
your proposal for Q13 a lot -- ratified"): (1) THE CERTIFICATION MECHANISM — no
verification spend until the owning lane writes the exact chain from a specific
candidate result to a named breakthrough into this ledger and the captain
certifies it; verification then flows freely along the certified chain. (2)
OFF-LEDGER RECONNAISSANCE — load-bearing candidate results get fresh-context
adversarial reads as captain-side (sponsor-covered) workflow work before launch;
no fleet spend, no tier consequences. (3) THE BREAK-GLASS — a certification may
fold in a narrow verification of a single unverified link in an
otherwise-complete chain, recorded as exactly that. The verify-tripwire line of
the next run's armed table is chartered exclusively to named certified-chain
items; drift of that line into a general steward pool is a violation of this
law.

**The next-run arming pre-commitment, the sponsor's words verbatim:**

> Can we arm the full $50K ($45K + $5K reserve) out of the gate, but keep the
> initial allocations to sub-nodes as already specified. All this means is a
> standing allowance for you as captain to increase further as needed.

Scope: the next run arms 45,000 at the root with a 5,000 reserve; opening
sub-node caps follow the ratified panel table (port 7,000 / g1 6,000 / g2p 5,000
/ g0 4,500 / kernel 2,500 / root own-deck 2,500 / research 1,000 /
verify-tripwire 1,500 ≈ 30,000 allocated); the ~15,000 unallocated armed balance
is the captain's STANDING RE-ARM ALLOWANCE (increases at the captain's judgment,
recorded here as they land; the pre-priced V-surge 2,000 and K-surge 1,500
tranches draw from it on their named triggers); the 5,000 reserve moves only on
a fresh sponsor word.

**The per-run spend law, the sponsor's words verbatim:**

> all spend is always per-run, never lifetime (we should not be adding *any*
> lifetime tracking)

Scope: harness accounting is per-run by design, permanently; cumulative
accounting lives in THIS ledger alone — at every node restart the new run's
`max_cost` is priced from the ledger remainder (cap minus the ledger's recorded
prior-run spends), the run-1 re-arm law made permanent.

**The editable-tooling amendment (supersedes the tool-source freeze for the next
run), the sponsor's words verbatim:**

> Since we are making changes to wiki/fractal that I want to stress test and
> create PRs for before releasing, venvs must use editable installs of
> wiki/fractal for this next run.

Scope: the run-2 `collatz` venv (sponsor-created, captain-owned) carries
EDITABLE installs of plasma-wiki and plasma-fractal from local checkouts; the
launch battery records both checkouts' git SHAs and dirty state at every launch
(in place of PyPI pin checks) and the wind-down re-verifies; upstream changes
ship as PRs after the run's stress test.

**The check-in rulings (budget and mandate), the sponsor's words verbatim where
they stand alone:**

> Let's run the pre-attack run prior to the next attack run as an independent
> run

> Just to be clear, these are bounties paid to agents' budgets, yes? If so, I
> approve, and I am also fine with increasing the bounty amounts for more
> important lemmas. This should be a lever that the captain maintains (and crew
> nodes should be free to propose bounties to the captain).

Scope: (1) THE PRE-RUN — the outward-facing work sails as its own run before the
attack run: the prior-art debts, the literature and novelty checks that must
precede any paper, the cheap decisive computations (the moving-target
interval-avoidance count is ungated — no outside review is bought, ever, and
nothing waits on one), a measure-rigidity reading pass as one node capped at
1,000, and the unified-claim work; its budget envelope is priced in this ledger
before its go is recorded; the attack run arms afterward under the arming
pre-commitment above. No paper is drafted until the sponsor commissions it after
the pre-run. (2) THE SYSTEM TEST — the legacy node's owed close-out ceremony,
run on the new stack as the end-to-end test of it, is capped at 250 and priced
here before the node starts; the old run's working directories and branches are
deleted only after it. (3) THE ESCALATION FLOAT — of the attack run's armed
45,000, the 15,000 above the panel table is reserved for escalation draws (a
breakthrough-path boost, a second team on a distinct angle at a declared
breakthrough path, the pre-priced surges); escalation draws outrank re-funding,
and routine re-funding draws from lane under-spend or a fresh sponsor word,
never from the float — this replaces the standing re-arm allowance the
pre-commitment described. (4) BOUNTIES — a captain-maintained lever, never a
committed structure: the captain posts and sizes target lemmas by radio and may
raise the amount for a more important lemma; crew nodes may propose targets; a
win pays as an ordinary `max_cost` top-up to the landing lane only after
independent verification, recorded here like any re-arm. (5) THE
MISSED-DISCOVERY AUDIT — a standing audit of "nothing found" reports, about 150
a month, first sample after the first big merge, publishing a miss rate beside
the false-kill rate; it audits grading, not mathematics, so it sits outside the
verification law's spend bar. (6) GATED GRANTS carry an owner and a review date
in the captain's own per-run directive ledger, never in this page.

## Armed

The solve campaign — the fleet at the conjecture itself, under the crew canon.
The armed decomposition (the operator checklist's P6 table is the itemized
record; caps re-set via `node config set`, confirmed old → new):

| lane                                                         | cap (USD)  |
| ------------------------------------------------------------ | ---------- |
| g0 front (sponsor blanket +1,500)                            | 9,200      |
| g1 front (concentration re-arm; +6,000 realization earmark)  | 15,000     |
| g2p front (incl. converted tranche + released mod-2 earmark) | 13,500     |
| research (chartroom)                                         | 4,500      |
| scout (crow's nest)                                          | 2,496      |
| steward opening docket #1                                    | 150        |
| root own-deck allowance                                      | 3,500      |
| root verify pool (standing)                                  | 3,750      |
| port-program lane (the keyhole)                              | 5,000      |
| port scout (sponsor-authorized)                              | 700        |
| kernel lane (KERNEL-NEXT lifts; Phase-2 (b) extension)       | 2,000      |
| digit-forcing door program (sponsor-armed, concentration)    | 3,000      |
| **armed total (root `--max-cost`)**                          | **61,446** |

The front rows and the root total above are reconciled to the live registry
read-backs (`fractal node list` caps; root `config.json` max_cost) — the
sponsor's concentration approval (33CB3FC3 approved in full, send 6431FFE8: g1
9,000 → 15,000 with +6,000 earmarked to the realization lane; the root door
program 3,000 armed; g0 7,700 → 9,200 under the blanket; root 50,246 → 61,446)
executed captain-side, with the kernel Phase-2 extension (1,500 → 2,000) and the
three fidelity/regrade stewards (450, drawn from the verify pool, raising its
standing row 3,300 → 3,750) executed first-mate-side via `node config set`.
Reconciled at the captain's pen: the lane rows sum to 62,796, which is 1,350
above the 61,446 root cap. That difference is exactly the three margin draws —
400 to the verify pool, 450 for the steward wave, 500 for the kernel Phase-2
extension — each executed at its lane via `node config set` and each drawn from
the tabled re-arm margin, without a matching raise of the root cap. The lane
rows are therefore the true armed figures and the root cap lagged them by the
drawn amount; no lane ever spent against an unarmed row. The discrepancy closes
with the run: the fleet is at anchor and the next campaign arms fresh from its
own ratified table rather than inheriting this one. First-mate clerking only
beyond the named `node config set` executions.

Tabled, never armed: the re-arm margin (6,500 — 400 drawn to the verify pool
under the KERNEL-NEXT policy, the two-cycle survivor fidelity audits) and the
captain's reserve (the remainder, up to the ceiling). Re-arms price the
remainder above the last exit spend, never at or below it; scout re-arms in
whole priced iterations; manager closeouts priced backward from the closeout.
The port-program lane's pre-charter (~2,500) is payable from the margin only on
its arming triggers. A lane whose re-arm is an item of a proposal before the
sponsor is not topped up by the captain while the ruling is pending — a captain
re-arm would pre-empt the decision. The lane runs on its remainder; only a hard
wall reached before the ruling earns a minimal bridge from the tabled margin,
sized to the in-flight commitments and recorded here.

## Position

AT ANCHOR. The wind-down is complete: all eight ordered lane closeouts landed
with estate maps (six by DRAINED radio; port and g0 artifact-verified after
silent radio drops at their finish gates), every terminal estate branch is
merged, and merge-up #3 carried the whole drain to `main` under the full screen
(C1 helm captain-pen deliverables admitted; C2 all custodian-pen by branch
history; C4 warrants verified; gates green: ledger, wiki lint ×3, reflint,
pytest 184, lake build 8,810 jobs + audit PASS 4,883 constants / 155 modules /
30 claims). The fleet is quiescent — no loops, no seats — and the runtime
environment is under refit (a dedicated campaign venv replaces the personal
pyenv env before any relaunch). Relaunch requires a fresh sponsor go.

Cumulative fleet spend is approximately 42,000–43,000 of the 61,446 armed
(~68–70% of armed, ~42% of the ceiling): the 32,000 pre-outage baseline plus
drain-phase and closeout spends. Harness counters are per-run by design and
reset at every restart, so this ledger is the sole cumulative record — the
arrangement the per-run spend law fixes permanently, not a gap to be closed. The
figure is a reconciled approximation: restarts across the outage and the pause
partition the trail into per-run segments, and the exact per-lane split is not
recoverable from the harness.

Standing results at anchor: L582 and L683 at tier 2 (the two full kernel
triples); the ratio-corridor TIF kill at the audit ceiling (two blind
independent cycles); the digit-forcing door program's bar met (L696–L699
candidate proofs — the staged 250 pooled fresh-context pass is a relaunch intake
item); the keyhole definition program carrying a machine-checked rigidity core
(L690–L692) plus the orbit-selection functional (Read ⟺ S = 0); three
upstream-hunter keyhole-candidate families with self-auditing certificate chains
queued for port grading; the campaign's #1 ranked open instance (T_pf(128/243)
irrational in Z_2) very likely already published (Bugeaud–Yao 2017 via a
machine-proved affine transfer; the author manuscript is shelved at
math/library) with an unconditional certified partial in hand (any rational
value forces max(|p|,|q|) > 2^617, 110/110 degrees certified). The verification
economy stands calibrated on both edges: zero false survivals, meaning no
refuted row ever passed through the verification channel into consumption — no
row at the two-cycle audit ceiling has been refuted, and the one first-cycle
tier-1 booking later refuted as stated (L596; core surviving both cycles,
repaired, tier 0) was caught by the second, structurally disjoint cycle before
any consumer read it; a naive reading of the clause over raw ledger history ("no
row ever went survived → refuted") is false on L596 and is not what is claimed.
Measured false-kill 0/5. Estate map of record: `helm/chart.md` (cold-relaunch
reading order inside).
