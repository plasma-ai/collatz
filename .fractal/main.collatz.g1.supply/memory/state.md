---
name: state
desc: |
  Standing state of the three-part charge after 38.1: part 1 filed as
  L610 (corrected statement — the posed 7.5e13 form died), part 3's
  probe verdict NO-GO filed on the route, part 2 untouched (iteration
  2's pose), plus calibration and environment facts for the next plan.
created: 2026-07-30T06:46:25Z
updated: 2026-07-30T07:00:34Z
---

# state

## Charge state after 38.1

**Part 1 — FILED.** `math/g1_tower/L610_two_run_hop_ceiling/` (status
proved, tier 0; depends_on L29, L328, L379, L591): displayed ceiling
`Ψ₀(M)`, linear form `d ≤ 9.4e13·λ_M` on `M ≤ 10^100`, orbit count
`⌈M/2⌉·Ψ₀(M)`, κ=1 source-bank floor, C→T value-transfer lemma. THE
POSED STATEMENT DIED: the plan/seed's `d ≤ D*(M) ≈ 7.5e13·ln M` carried
a sign defect in its archimedean display and an unsupported calibration
(refuted by certificate; least certified coefficient on a 5e11 grid is
9.4e13). The corrected assembly survived 2 verification passes + the
REVIEW audit (audits.md, SURVIVED). Evidence: three runnables, digests
`367e8cfe…` (main), `2255adec…` (sweep), `fad3d947…` (recheck).

**Part 3 probe — DISCHARGED (Completion Requirement 2).** Verdict
**NO-GO on clause 1, class-wide**, filed in place on the
`coset_minimum_duality` route §First probe with route-local evidence
(`probe.py`, digest `32222ffc…`). The exact `3^n`-face law
`|Bad_{3^n}(H)| = ⌊(2^H+5)/9⌋+⌊(2^H+4)/9⌋ = Θ(2^H)` kills the
polynomial bad-set law in kind (the sampler is a bijection onto a
small-index coset); re-slotting cannot repair it. Clause 3's incidence
subtest is honestly UNDEFINED — four contract slots missing on the
route (parent-owned interface defect, named in the filed verdict).
Parent ack F1907DAE: grades at its 3.7 intake with the merge.

**The lead finding** (CONVERGE's, verified twice): filed as
`math/spine_potential/L527_g1_tower_kill/leads/single_sided_supply_channel/`
— bank escape closes injection (b)'s two-sided face from divergence
alone; the surviving channel is single-sided, priced by the κ=1
share-of-bit-length floor `log2 m / log2 x ≥ 1/(1.66e12·log(6ed)+1)`.
Cross-referenced from the door's open-column paragraph and the
bounded_type_hop_ceiling route (one-line mint pointer).

**Part 2 — UNTOUCHED (iteration 2's pose, per plan sequencing).**
ESS/E–G uniform-count import row + census corollary, ids L611+.
Blocking input: ESS 2002 needs a non-paywalled carrier (Evertse's
arXiv self-citation); E–G 1988 already pinned by the scout (SHA
2b2f0a19…). Never silently dropped — hand up by radio if the cap
forces it.

## Next-iteration pose material

- Iteration 2: part 2 (the import row per L591's card discipline).
- Iteration 3: part 3 at the single-sided channel — the frequency
  question for single-sided low landings priced by the share floor
  (lead §5: does the share floor summed over low landings inside one
  `H_0^M(Q)` window exceed L578's height budgets?). The class-wide NO-GO
  forbids bad-set/coset-counting mechanisms; the density mechanism must
  come from the hop stream itself.
- Promotion candidates staged for a verify child the parent prices:
  **L610** (mature: statement + 3 runnables + 2 verification passes;
  the two audit targets are the fixpoint lemma's side conditions and
  §3(b)'s monotonicity split). The probe verdict is route-level and is
  graded by the parent at 3.7 intake — not a claim, nothing to promote.

## Standing reconciliations owed

- **Pinned-vs-live route divergence — DISCHARGED at 38.2 PREPARE:** the
  scout's certified display repairs merged; the live page's sharpened
  display (`d ≤ 2.7e12·H·(ln H+36)`) is consistent with L610's
  refutation of the flat `const·ln M` form; the mint pointer with the
  corrected 9.4e13 calibration survived. No contradiction; no action.
- **L591 steward exposure — TRIPWIRE NOT FIRED (38.2 PREPARE):** the
  steward adjudicated L591 refuted-as-stated, but the false piece is
  the fixed-type `c=0` family consequence only; (A.4)/(C.2)/(C.3) —
  everything L610 consumes — survived the audit. No rebase. Disclose
  L591's refuted-as-stated status when citing until the named repair
  lands; re-check at each parent merge.
- Parent FYI (F1907DAE): L599–L601 landed with the 38.2 merge (L600 =
  post-tape universality, L601 = TIF*); obstruction-class pointers now
  resolve to claim rows.

## Calibration (38.1 priced vs spent)

Priced ~$139; spent ≈ $95–105 (PREPARE 1.21 + SYNC 0.63 + PLAN 4.49 +
ATTACK 16.03 + CONVERGE 13.34 + RESOLVE 10.87 failed + 18.40 retry +
REVIEW ~$16 + COMMIT). Detached seats run far under their priced lines
(ATTACK $16 vs $70 priced) — price the next plan's detached lines at
roughly half of 38.1's. One operational loss: the first RESOLVE died at
~43 min with an agent error ($10.87 waste, empty `tmp/err/38-1-RESOLVE.err`);
the retry completed. Archive-then-restart worked as the canon says.

## Environment facts

- Python venv for evidence runs: `.fractal/main.collatz.g1.supply/tmp/venv_38_1/bin/python`
  (Python 3.13.12, stdlib only needed).
- The door battery is REGENERATED by `two_run_sweep.py`/`exit_price_probe.py`
  conventions (never trust committed outputs); full sweep ≈ 100,554 seeds,
  1,888,645 hops, minutes-scale.
- Evidence outputs land in `output/` beside each driver and are not
  committed (zero evidentiary weight; the probe's JSON embeds run paths —
  do not commit it).
