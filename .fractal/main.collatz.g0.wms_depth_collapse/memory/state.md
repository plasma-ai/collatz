---
name: state
desc: |
  Node state of record — verdict path, artifacts of record with digests,
  the 32.2 frontier, and pricing calibration. Pruned, never appended:
  this page states what is true now.
created: 2026-07-30T05:37:35Z
updated: 2026-07-30T05:37:35Z
---

# state

## Position after 32.1

**Verdict path: rule-holds — completion path 2 (hardened-for-minting).**
The failure branch was correctly not taken (no falsifier exists on the
attempted frame list). All four done-condition items of the 32.1 plan
graded MET (RESOLVE section 3, audited at REVIEW). REVIEW audit verdict:
SURVIVED (see audits page).

Bar coverage as it stands (all tier 0, author-recorded, audit open):

- **Bar item 3 — covered whole at candidate-proof rung.** j = 8 by
  ATTACK's rule R_8 (four cases F_0/F_3/F_2/F_1, depth r = 6, m = 2);
  j = 10,11,12,13 by CONVERGE's Theorem H draft (shared threshold triple
  (A,B,C) = (683, 8132, 15581), depth index r = 8, Lemmas E/R/V).
- **Bar item 4 — open, reduced to selector assembly.** CONVERGE reduced
  it to one size lemma (S1); RESOLVE PROVED (S1) (C-R1, explicit
  Archimedean window for K_{r,j}) plus (S2) — the remaining work is the
  selector theorem assembly (obligations i–iii, RESOLUTION.md section 5).
- Bar items 1/2/5 met at candidate standing (L618 dossier; exact base
  tables both conventions; gcd-after-size with the CG fence). Bar 6 out
  of this cell's charge; bar 7 is the parent chain's act.

## Artifacts of record (scratch, staged for 32.2 / the verdict staging)

All under `.fractal/main.collatz.g0.wms_depth_collapse/tmp/`; digests
are the bytes verdicted.

| artifact | digest (sha256) | standing |
|---|---|---|
| `attack/rule_dossier.md` (REPAIRED at REVIEW: move line `(e_{S_i}, e_{S_i+1})`, tie line `e_{S_2}=1`) | `3745f6ed04807497b20a593cf53e2a810f7cad6619811854bec11b81ab1d8e70` | candidate proof, j = 8 |
| `attack/rule_certify_j8.py` (exit 0 on the repaired dossier, report canonically identical to booked) | `6f8bded1a2fa92f4583af30ff6ed6f28eebe1649163b51574165719564f4cc14` | exact checker |
| `converge/promote/horizon_extension_draft.md` | `fb1830029a6193518eb8d2ba439fb7e1abba4d6b56040b4faf281a6bc512e193` | candidate proof, j = 10..13 |
| `converge/horizon_rule_prove.py` | `cd884d2b967895ad0b41715b672a477f1ec41bf68d2234d903100dd92db61660` | exact checker |
| `converge/promote/selector_reduction_draft.md` | `e7f02b6da0b2c117a38a81b568c8adf73c666e33f51f5d7d6d8e0caca0084d09` | bar-4 reduction note |
| `converge/selector_reduction.py` | `6725e6e569d28d9965bbaa9be7ce9d5838c041ac0a0dda2d08047fce4d7990b1` | validated measurement |
| `resolve/promote/s1_size_lemma_draft.md` | `8710a88ff5fcde75ce004f062280ebcad7945302762a4fb08b0db6ef205102a0` | (S1)+(S2)+Delta candidate proof |
| `resolve/s1_size_lemma_check.py` (re-run green at REVIEW, 24 PASS) | `2ca61aea2a273beaa0d92ce7bfb7b598b23b5e693bbb98a72454b20fe0dedcb1` | exact checker |

The pre-repair dossier digest `10ddaa71…` is what CONVERGE/RESOLVE
verdicted; the delta is exactly the two named repair lines (confirmed by
independent derivation at REVIEW; checker re-run green on the repaired
bytes, report unchanged).

## Frontier for 32.2 (the pose material)

The selector theorem (bar item 4) per RESOLUTION.md section 5:
hypotheses (H1) Cond_3-failing convergent j >= 8; (H2) depth r <= j-2,
gcd(D_r, D_j) = 1; (H3) Corollary D's inequality (proved sufficient
window condition, now unconditional given S1/S2); (H4) the depth's
finite tie-slice data. Obligations: (i) the eleven-family endpoint
comparisons made symbolic (F_0 worked as template in RESOLUTION.md
appendix; formula-vs-true gaps conservative at every horizon level);
(ii) Lemma V's slice hypothesis folded as (H4); (iii) the universal
quantifier: framed-mu form or per-level (H3) hypothesis (C-R5: the
quantifier is q_{j+1}-loaded — a giant partial quotient sinks any fixed
depth, so the all-levels form is irrationality-measure-framed).
At statement time: full five-test kill battery re-run, census
conventions in the statement, j = 3,4,5,6 boundary verbatim, then STAGE
(door directory + evidence/depth_free/), completion radio at priority 7,
`node finish`.

Known calibration: (S1) residual 0.7769 bits at (r,j) = (11,13)
(consecutive-ones CF region) vs CONVERGE's 0.5-bit measurement on its
45-pair domain — both correct on their domains; the draft carries the
reconciliation. F_2's j = 8 margin is 1.96x (under one bit of headroom):
threshold triples are near-forced, never slack.

## Pricing calibration (for the next plan)

32.1 actuals: PREPARE $0.92, SYNC $0.51, PLAN $4.02, ATTACK $18.58
(priced $50 — codex-capped seat ran far under), CONVERGE $11.21 (priced
$12), RESOLVE $18.29 (priced $6 — overran its line carrying the problem
further: proved S1; per the attack-charge rule this is calibration, not
defect), REVIEW+COMMIT remainder. Iteration total well under the $85
cap; tranche $300 with ~$230 remaining at REVIEW — one full iteration
plus wind-down comfortably inside cap minus reserve.

## Process learnings

- The whole-statement fidelity failure mode of record: the dossier's
  move-definition was off by one from its own u_i formula and the
  committed instrument convention — caught by CONVERGE, confirmed
  independently twice. Statement conventions must be derived against
  the instrument of record (`combined_frame.py`: `letters[s-1] += d;
  letters[s] -= d`), never restated from memory.
- The activity table's ATTACK rows carry no model field; the model that
  served ATTACK is unrecoverable from the record (CONVERGE flagged for
  the operator; carried in the parent radio traffic).
- A first-draft driver that hardcoded the CF of log2(3) from memory was
  wrong from index 18 on; the three-precision stability check caught it.
  Never take the CF from memory — compute and pin it.
