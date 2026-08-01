# L601 disclosure repair — correspondence surface (EXECUTED landing)

Status: the byte-set this surface describes LANDED in the tracked tree
at iteration 139.2 (five files: `lean/Audit/Main.lean`,
`lean/Collatz/G1Tower/L601_TapeInfinitudeForm/{Statement,Fidelity,VacuityFamily}.lean`,
`lean/Manifest.json`). This directory exists for the root-commissioned
fresh non-author L601 re-audit: it is the statement-correspondence
record, not a pending landing procedure.

- `CORRESPONDENCE.md` — the author-seat correspondence note, byte-exact
  as staged at ATTACK (sha256
  `2da433bdcfb9ca253be1fd2e867d01c45b81b5f8fc25f0a2906f63bf71300eaf`).
  Its manifest/module counts (29 claims, 150 modules) and its
  `lean/Audit/Main.lean` line anchors are landing-time measurements;
  later landings change the totals and may shift the anchors — read
  them as authored at the 139.2 landing.
- The defect this repairs: verify_l601_fidelity2's graded verdict —
  the old `Fidelity.lean` docstring cited a `w_b`-family/"fidelity
  report" source with zero matches at sanctioned pinned paths, and
  `Statement.lean`'s conventions block omitted the continuum-stratum
  materiality. The steward's frozen harness and report live on branch
  `main.collatz.verify_l601_fidelity2` (steward pin `7840f2ce`); its
  two source-location legs locate against the repaired bytes, and its
  `--require-located` negative still reproduces the defect at the pin
  (the harness can fail).
- Fence facts a re-auditor should know: the repair is docstring-only on
  `Statement.lean` (declaration-bearing suffix proved identical to the
  steward pin); `Proof.lean`/`Minimal.lean` untouched;
  `VacuityFamily.lean` sits in `namespace Collatz.L601`, imported only
  by `Fidelity.lean` — the claim triple's closure, `depends` row, and
  claim surface are unchanged, and the ledger tier cell was not
  touched (L601 remains tier 0 pending the fresh re-audit; the `math/`
  card-note half of the disclosure is the g1 front's pen, not this
  lane's).

Verification chain at the landing (all tier-0/rung-labeled, no tier
asserted): ATTACK fresh-clone gate (8805 jobs, AUDIT PASS 4749/150/29,
double-emit deterministic); CONVERGE independent re-derivation of every
quantitative step + purged-clone rebuild + steward-harness re-run;
RESOLVE adjudication with own re-runs; REVIEW's own independent
simulation (margin minimum 259 reproduced, negative controls fire) —
records in the node's audit ledger (memory `audits.md`, entry 139.2).
