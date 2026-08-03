---
name: state
desc: |
  Per-target status board for the kernel lane's docket --
  what is landed, staged, in flight, and untouched, with the live
  blockers named -- and, under the sponsor wind-down order, the
  lane's closeout estate map. Pruned to current truth every REVIEW,
  never appended as history.
tags: []
sources: []
created: 2026-07-31T00:06:47Z
updated: 2026-08-01T04:21:25Z
---

# state

## WIND-DOWN (sponsor order, p9 `5F739692` relayed `0DE35EF3`; binding)

Controlled drain to port: NO new spawns or re-arms; the in-flight
iteration runs to COMMIT per canon; everything valuable filed; backlog
graded; cheap owed repairs landed; anything not cheap filed as an OPEN
ITEM with exact shape and price on the owning page; the estate map
below is the closeout deliverable; when the closeout iteration COMMITS,
radio the operator (node `main`) subject `DRAINED: main.collatz.kernel`
and stop spawning seats. The p6 nod `8723E6A2` additionally BARS the
sharedDeps shared-machinery build (OPEN ITEM filed instead, see estate
map). **MANAGE's sequencing decision (139.3): 139.3 IS the closeout
iteration** — the estate map is complete, no children are at sea, the
scout is retired-by-order, and nothing valuable remains in scratch —
so COMMIT posts the iteration one-liner and then the
`DRAINED: main.collatz.kernel` radio to the operator (node `main`) at
the COMMIT boundary, and no further seats spawn. Census at 139.3
MANAGE: both children (`l683`, `l683o3`) long-COMPLETED and integrated
(spends $54.75/$200 and $108.32/$260); no stalls, no OR-routes, no
merges owed. The tmp clone sweep was proposed and DECLINED by the
operator mid-step — the disposable clone trees (~15 `.lake`-bearing
lean clones + one gate_copy, ~130 GB apparent, far less real via
reflinks; volume 1.3T free) remain on disk, deliberately untouched;
any future sweep is the operator's call, not a node reflex.

## Target board (as of 139.3 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **TIER 2 — HOME** | Kernel triple + pin landed 70.2; non-author fidelity audit confirmed; ledger row `proved \| 2 \| Collatz.L582.claim`. No lane action remains. |
| L683 | **TIER 2 — HOME** | Triple + pin landed 70.6; FIDELITY-CONFIRMED; row `proved \| 2 \| Collatz.L683.claim`. No lane action remains. |
| **L325** | **KERNEL TRIPLE LANDED + PINNED (139.3) — the lane's third triple; Phase-2-first target complete** | `Statement/Proof/Fidelity.lean` beside the seven stage-1 modules at `lean/Collatz/G2Divergence/L325_DivcloseEquivalencePackage/`; `Collatz.L325.statement = partA ∧ partB ∧ partC ∧ partE` (the row's COMPLETE clause set (a),(b),(c),(e), no (d)); claims 29→30, `depends: []`, exact trio, `sha256Unfolded` `e11ae3f2…` reproduced in three independent clean-clone gates (ATTACK/CONVERGE/RESOLVE) + this seat's own 16-probe transcription run; Fidelity landed with the retitled base-cases heading (comment-only license, manifest-neutrality proven by execution). The `lean:` pin applied — row `proved \| 1 \| Collatz.L325.claim`, tier cell UNTOUCHED — consuming the LAST `51FAA0B7` application (E7EC705B; conditions (a) held, (b) g2p radio sent 139.3, (c) battery at this REVIEW). Correspondence for the fidelity auditor at `staged/l325_triple/` (base + adopted disclosure addendum: conditional dyadic bracket is the ONLY faithful ℝ rendering; (e) binds the TAIL's P_∞, safe direction; filed x_{s₀} is the T-clock value; whole-row pin closes by `simpa` with measured non-laundering; vacuity profile of partC/partE faithful to the row's conditional character). Audit SURVIVED (audits.md 139.3). Remaining: the root-commissioned non-author fidelity audit — the tier-2 gate — an OPEN ITEM under drain. |
| L619 | **KERNEL TRIPLE LANDED + PINNED (70.8)** | Row `proved \| 0 \| Collatz.L619.claim`. Remaining for tier 2: root-commissioned fidelity audit (open item under drain). Correspondence at `staged/l619_core/` + `staged/l619_dossier/`. |
| L581-PI | **KERNEL CONTENT LANDED + CAP DISCHARGED** (70.2/70.4/70.5) | Six modules + orbit instance; zero claim surface by design; L326 cap discharged in kernel (sharp 40/27 + headroom beside it). Correspondence at `staged/l581_pi/`. Remaining: fidelity audit (open item under drain). |
| L393(a)+(b) | **KERNEL CONTENT LANDED** (70.3/70.5) | Three modules + actual-orbit faces; zero claim surface; (c)+(d) permanently out of fragment scope. Correspondence at `staged/l393/` + `staged/odd_point_connector/`. Remaining: root's cheap staging-README re-audit (open item under drain; blocks cross-linking). |
| L601 | **Lane-side CLOSED (139.2); parallel g1 landing noted (139.3)** | Row `proved \| 0 \| Collatz.L601.claim`. Lane's `VacuityFamily.lean` + both disclosure repairs landed 139.2. g1's 134.2 landed the card note (their half DONE) + a PARALLEL materiality witness (`PdFreeStratum.wB` + `VacuityHarmless.lean`) on `main.collatz.g1` (`98CEADAD`): both witness modules coexist (different names, both additive); when the branches merge through the tree, keep both modules and weld the Statement/Fidelity disclosure docstrings to cite both (semantics-inert both sides). Root's fresh re-audit: OPEN ITEM at g1's pen (~$150), NOT commissioned under drain; port's tier-2 gate waits on it. |

## ESTATE MAP (closeout entry per the wind-down order)

**Claims at this front, tier + one line each:** L582
`proved|2|Collatz.L582.claim` home; L683 `proved|2|Collatz.L683.claim`
home; L325 `proved|1|Collatz.L325.claim` kernel triple landed+pinned,
fidelity audit open (the estate's ripest fruit — one root-commissioned
audit from tier 2); L619 `proved|0|Collatz.L619.claim` triple
landed+pinned, fidelity audit open; L601 `proved|0|Collatz.L601.claim`
lane repairs complete, root re-audit open (g1 pen ~$150), merge-time
docstring weld noted; L581 `proved|0|` PI core kernel-landed (no claim
surface by design), fidelity audit open; L393 `proved|0|` (a)+(b)
fragment kernel-landed, staging README re-audit open.

**Ranked open questions, walls named:**

1. **The four fidelity audits** (L325, L619, L581-PI, L393 README) —
   root-commissioned, non-author; each converts a landed kernel product
   into (or toward) tier 2. No lane action possible; the wall is
   commissioning bandwidth, now the drain.
2. **Phase-2 lift feasibility** — documented whole at
   `staged/phase2_lift_recon.md` (CONVERGE 139.3, custody-passed):
   (i) **L328 rests on Rhin 1987**, absent from pinned mathlib
   (checked, not assumed) — gates L371/L372 uniform tails; honest shape
   is a conditional lift `RhinProposition → L328statement` + the
   elementary certified-window half as a genuine partial. (ii) **G0
   finite content exceeds kernel scale** (L369's 1.04e9 census;
   `native_decide` forbidden) — honest shapes: named census predicate +
   lifted reduction, or small-scale clauses only. (iii) **L577 is the
   one dependency-ready target** (`depends_on: [L527]`,
   `Collatz.L527.statement` resident; row's two fences loud; seed-27
   negative-control witness ready). (iv) **L527/L529 are
   statement-only surfaces** — "consuming L527" consumes a hypothesis,
   not a theorem. Under drain: documentation, not a work order.
3. **Residual fingerprint blind spot** (bare-`Collatz` namespace,
   24/29 measured) — OPEN ITEM with shape + price (~$25–40) filed on
   `wiki/lean_authoring.md`; build BARRED by `8723E6A2` under drain.
4. **L601 merge weld** — docstring-level, semantics-inert, executes at
   whichever pen merges the two branches; both witness modules kept.

**Where the artifacts live:** kernel modules under
`lean/Collatz/{G2Divergence/L582_…,G2Divergence/L581_…,G2Divergence/
L325_DivcloseEquivalencePackage,G0Cycles/L619_…,G1Tower/L601_…,
SpinePotential/L683_…}` (+ the odd-point connector modules);
`lean/Manifest.json` generated, 30 claims at this branch tip;
statement-correspondence packs for the fidelity auditors under
`<node_dir>/staged/` (`l325_triple`, `l619_core`+`l619_dossier`,
`l683_triple`, `l581_pi`, `l393`, `odd_point_connector`, `l582`,
`l601_disclosure`), all custody-clean (staleness linter: 42 files, 0
findings); the linter itself at `<node_dir>/scripts/staleness_lint.py`
(exit 0/1/2; JSON/TSV/MD reports; known limits in conventions.md); the
audit ledger at `memory/audits.md` (one SURVIVED entry per iteration,
fingerprints attached); pricing law at `memory/calibration.md`.

**Start here (next leg):** the lane's product is kernel triples and
their correspondence packs. Read the target board above, then
`memory/audits.md` 139.3 and `staged/l325_triple/` for the house
standard a landing must meet. The highest-value first move is
commissioning the four open fidelity audits (L325 first). Before any
new lift, read `staged/phase2_lift_recon.md` — it prices the walls the
next ATTACK would otherwise rediscover — and reconcile every row live
in `math/lemmas.md` (the pointer block is never a cache). The grant
pattern for pins is E7EC705B's: existence-only, tier cell untouched,
same-iteration courtesy radio, battery green before COMMIT. Six
unconsumed W2/W3 grant applications exist but each unlocks only on a
scratch-verified, faithfulness-walked triple.

## Live blockers

- **Root-side queue (nothing owed lane-side):** the four audits above,
  all OPEN ITEMS under drain.
- **tmp/ scratch:** 139.2 CONVERGE/RESOLVE reflink clones (~2 GB real)
  plus 139.3 gate clones (`tmp/converge/gate/run1`,
  `tmp/resolve/gate/run1`, both APFS reflinks) — disposable now the
  byte-set is landed and gates are green; MANAGE sweeps at its
  discretion from the 139.1 floor.
- **Battery side-effect convention (found 139.1 MANAGE):** FULL
  evidence legs re-run other fronts' `evidence/main.py` and can rewrite
  their committed outputs with run-noise and drop new untracked output
  files. Outside this lane's write fence: restore tracked ones to HEAD
  bytes (`git show HEAD:<f> > <f>`) and delete stray untracked outputs
  before COMMIT — the battery's evidentiary weight is its green log,
  never the output bytes. ALSO: `wiki update --path math` will
  auto-link a stray evidence output into the front's evidence index —
  restore that index to HEAD bytes too (seen 139.3 at L315's
  keyhole_ladder_rigidity).
- **The dependency fence (Seam B):** unchanged — plain decls only, no
  `Collatz.L<m>.*` constants in any closure (L325's triple landed
  within it: `depends: []`).

## Standing notes

- **Reusable asset (139.1): the quantitative clock dictionary**
  (`tclockP_eq_divcloseP` + `nextOddIndex_eq_oddSteps` +
  `oddPointNat_oddSteps`, TameWindow.lean) — transfers correction
  products exactly between the T-clock and the odd-point clock; routed
  to g2p 139.1. Door contact: `face_internal_contradiction`'s
  non-sweeper half is kernel-certified
  (`divclose_infinite_tame_forces_divergence`) — not an unlock; a
  future sweeper instrument meets a certified partner.
- **Plain-namespace hygiene (70.6, non-blocking):** nine generic
  unprefixed L683 names + L325's `TOrbitDiverges_iterate`/`oddSteps_succ`
  in the shared `Collatz` namespace; promote to `Collatz/Core` only in
  a dedicated core-refactor iteration, never as a side edit.
- **L326 sharp-constant finding (70.4, Tier-0, radioed to g2p):** filed
  GLOBAL CAP `(10/9)e^{1/3}` provably not sharp; `40/27`
  kernel-certified; true constant `4/3` (computational); per-term
  supremum `1/ln(4/3) = 3.4760…` independently reconfirmed at 139.3
  CONVERGE. Owner action is the g2 front's.
- **L581 live-row note (70.9):** the ledger row L581 reads tier 0, no
  pin, no separate L581-PI row; the commission pointer's "(tier 1)" was
  the entry-criterion standing. No stale-pointer radio owed.
