---
name: audits
desc: Per-iteration audit verdicts on this node's central products — model stamp, timestamp, iteration label, product, verdict, fingerprint.
tags: []
sources: []
created: 2026-07-31T04:06:24Z
updated: 2026-07-31T04:06:24Z
---

# audits

## Claude (Fable 5) — 2026-07-31T05:28:54Z — 81.2

**Central product:** the wave-2 completion of the verdict-bearing report
`report/report.md` (rows FIDELITY refutation-failed; THMACD
refuted-as-stated; spares S1-UNDERCUT refutation-failed, S2-L614,
S3-POSTTAPE, S4-CLEARWALL, S5-WELDESCAPE refuted-as-stated) with the
extended harness (`harness/leg_fidelity_transcription.py`,
`leg_thmacd.py`, `leg_s1..s5`), 33 preserved author-rerun outputs, the
findings/correction radios, and the report-ready radio `C877F812`.

**Verdict: REFUTED** — one count sentence in the tracked report is
contradicted by the rerun; everything else survived.

The defect, precisely: report.md, THMACD (c) item 4, says the disjoint
leg "exhausted all 1,275 nonempty unions of r=4 cylinders at N=8". The
leg's own enumeration (masks over 8 distinct odd 4-prefixes at N=8)
exhausts all 2^8 − 1 = 255 nonempty unions, checking each at the five
values K = 0..4; 1,275 = 255 × 5 is the number of union×K CHECKS (the
leg prints `exhaustive_union_checks=1275` correctly). There are not
1,275 nonempty unions; the numeral is attached to the wrong noun. The
exhaustion claim itself is true and the coverage is as stated elsewhere.
No verdict, attack, or dependency reading is affected.

What survived my attacks, from fresh artifacts (scratch `tmp/audit/`):

- Contract check clause by clause: all 11 rows carry the exact six-part
  skeleton in binding order; 176 checklist items (16 per row) quoting the
  pinned canon verbatim with n/a filed as verdicts; Header and
  Independence updated with the 81.2 boundary facts matching command
  output; Batch ordering names every spare's disposition; verdict words
  in full; zero occurrences of the word "tier" anywhere in the report.
- Fresh pin re-extraction (`git archive 879fe71b…` into `tmp/audit/pin`)
  confirms every attacked display: the THMACD page's "Conditioned on ANY
  event" (line 91) with no positive-probability fence anywhere on the
  page; the unqualified "≤ 5% relative deviation" summary (line 140);
  R_N defined through "the dictionary residue (L600)" (line 87); the
  collision page's every-K CAP formula appearing once in withdrawn
  grammar (lines 249–250), the labeled h_1 ≥ 1 relaxation (line 261),
  the B1-only partition sentences (lines 228–233), and the W★/D∈Π
  subsumption scope (lines 67–69).
- Load-bearing evidence re-run fresh by me:
  `timeout 1500 python3 harness/run_all.py` printed `LEGS=11 FAILURES=0`
  (full stdout `tmp/audit/run_all_audit_81_2.out`), each leg printing its
  named failing inputs — no decoration legs; leg_thmacd reproduced the
  empty-event counterexample, the exact 33303/76777 > 1/20 G2@V=5
  deviation, the D=1 corner necessity, and the 9 boundary-family
  controls at exponents 24/32/40.
- Author-rerun outputs verified: `atom_correlation.out` contains exactly
  the cited 0.4207/0.4338/2.1553 deviations; `thmA_exact.out` ends
  "THEOREM A: exhaustively verified at N=16."; all five collision
  drivers and all three fence drivers end with their cited CHECKS/
  ALL LEGS GREEN lines.
- Live parent-ledger re-read at audit time: L577/L578 proved|1,
  L600/L601 proved|0, L260 proved|2 — matching every (e) section; the
  81.2 THMACD read is appended in `harness/live_dependency_snapshot.txt`.
- Radio ledger verified: `fractal radio sent` shows 5635BC27 (p10 THMACD),
  0D5F2251/B8D04648/D4A9E948/F760C756 (p8 spare findings),
  F0B17E7C/E9D532EB (p8 corrections), C877F812 (p7 report-ready, all six
  core verdicts in the subject, spare dispositions in the body) — every
  UUID the report names exists with matching subject and priority.

**Correction extension (same pass):** the defective sentence in
`report/report.md` THMACD (c) item 4 now reads "exhausted all 255
nonempty unions of r=4 cylinders at N=8 (1,275 union-by-K checks, five
K values per union)" — corrected to what the leg's enumeration and
printed `exhaustive_union_checks=1275` support. Sole tracked-text
correction of this pass; no verdict, attack sentence, or radio needed
correction (the sent radios never carried the miscount). The same
conflation in `tmp/execute/RECORD.md` is untracked scratch and left
as-is. Nothing else was repaired, extended, or finished by this seat.

**Fingerprint (last, after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash: the
whole 81.2 product lives under the excluded node tree, so the token
certifies the corpus surface (tracked diff plus untracked project
files, memory and node tree excluded) is empty. Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

**Central product:** the wave-1 verdict-bearing report
`report/report.md` (rows C0CHAIN, PROPW, PSILOCK, THMQ, each filed
refuted-as-stated) with the preserved harness `harness/` and the author
evidence re-runs under `harness/author_reruns/`.

**Verdict: SURVIVED** — not refuted by this pass.

Reasons, from my own fresh artifacts (scratch `tmp/audit/`):

- Contract check against `wiki/nodes/verify.md` clause by clause: parts
  (a)–(e) present per row; all 16 checklist items (8 canonical modes + 8
  named patterns) quoted verbatim per row with n/a filed as verdicts; the
  two pointed-elsewhere disciplines correctly absent from (b); header block
  and independence section complete (four isolation facts, inbox UUID log
  [none], subscription check); batch ordering present with pending rows
  named; verdict words spelled in full; no self-tier assertion.
- Fresh pin re-extraction (`git archive 879fe71b… | tar -x` into
  `tmp/audit/pin`, 58 files) confirms every attacked display in the frozen
  bytes: the unfenced `K(w↾N) ≤ log₂(M+1) + a·log₂N` (wall line 108, no
  N ≥ 2 fence on the page); the Ψ_desc row's "proved" unfenced coding
  inequality (door line 249); PROPW's `2d_i + 2 ≤ K` fence (line 158) and
  false equality `0.3·K²/8 − K = K²/26.7 − K` (line 163); PSILOCK's proof
  opening "L601's cylinder identity … gives" (line 258) and the
  "exactly the face L579 excludes" / "closes the LOCK axis" sentences;
  THMQ's `1.04·(25K²)^{1/3}` intermediate (line 267) and the "≈ 4.1K²/
  ≈ 16.3K²" approximate summation (lines 252–253).
- Independent arithmetic re-checks passed: 3·267 = 801 ≠ 800 (the equality
  is false, the inequality direction safe); (26/25)³ = 17576/15625 < 9/8
  (1.04 is not an upper bound for (9/8)^{1/3}); 225·20³ = 1,800,000 <
  8·61³ = 1,815,848 (the 3.05 repair is safe); corrected two-zero count at
  K = 2q is q(q−1)/2 − 10 = K²/8 − K/4 − 10 < K²/8 (the off-by-one is NOT
  benign for the displayed family alone — the repair needs the added
  one-zero family); at N = 1, R_1 = 0 the filed right side is 0 while
  prefix-free universality forces K ≥ 1.
- The L601 grounds are contractually sanctioned: report-contract (e) reads
  "a tier-0 load-bearing citation fails the claim's audit outright";
  live parent ledger holds L601 at proved|0; PSILOCK's dual reading is
  filed per the when-in-doubt clause. L579's pinned row requires a
  consecutive window with bounded gaps AND bounded banks, confirming the
  Observation-Z/consequence overreach finding.
- Load-bearing evidence re-run fresh by me:
  `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/run_all.py`
  printed `LEGS=4 FAILURES=0` (full stdout `tmp/audit/run_all_audit.out`),
  with each leg's named failing input printed (C0CHAIN N=1/R_1=0 +
  zero-carry + non-strict-threshold mutations; PROPW d=4,K=10,offset=0 +
  constant-depth mutation; PSILOCK divisor-5 mutation at seed 27; THMQ
  1.04 catch + 0.7K² rejection + witness-substitution rejection) and the
  standing 2^N−1/2^N−3/2^N−5 family present. No decoration leg found; no
  claimed-but-unexhibited attack found. Both priority-9 findings radios
  (`6C27FD67`, `8591C46C`) verified present in `fractal radio sent` with
  bodies matching the report.

Minor non-refuting notes: (1) the report's C0CHAIN (a) quote elides the
pinned label suffix "tier 0." from "(W2) (candidate proof, tier 0.)"
without an ellipsis — part (a) is own-words restatement, so not voiding;
(2) C0CHAIN (e) treats W2's proof as riding on L601 although the pinned
parenthetical offers an L601-free equivalent route for the asymptotic
conclusion — the report already records that the conclusion survives
repair, and the N=1 counterexample ground is independent and sufficient,
so the verdict is unaffected.

**Fingerprint (audited-state token, recorded after all writes):**
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, correct
by design: all wave-1 products live under the node's own excluded seed
tree, so the claim-bearing corpus surface is untouched. Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

(`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_demand_cluster/.fractal/main.collatz.g1.verify_demand_cluster`.)

***
