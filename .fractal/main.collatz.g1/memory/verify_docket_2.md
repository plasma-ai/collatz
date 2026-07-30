---
name: verify_docket_2
desc: |
  The staged commissioning spec for this front's second pooled verify
  steward — rows, dependency order, freeze procedure, cap, and
  profile. Status: STAGED, fires at the FIRST MANAGE after the mint
  wave lands (blocked on the root's id grant). Not silently droppable:
  if ids never land, this debt files on each surviving claim's roadmap
  at the finish gate.
tags: []
sources: []
created: 2026-07-30T00:15:00Z
updated: 2026-07-30T00:15:00Z
---

# verify_docket_2

**Status: STAGED — fires at the first post-mint MANAGE.** Priced at PLAN
3.4: **$150 cap** (root's measured economics: docket #1, five rows,
completed at $87.73/$150). Commissioning routes through
`wiki/nodes/verify.md`; the steward template deploys from
`wiki/nodes/steward/` with fills — bounded service, never solve-work.

## Docket rows (by name; minted ids substitute at commissioning)

Dependency order — batch 1 gates batch 2; rows within a batch are
independent:

1. **The linear-forms import row** (mints FIRST, queue order of
   record). The steward's charge here is the full
   quantifier-by-quantifier fidelity audit of every display against
   the frozen sources — the 3.4 seam pre-audit (NO DEFECT on the
   Matveev integer-A_j seam, de Weger's Kummer rider, and the BL
   squared-log seam, plus the specialization algebra) is its input,
   not its substitute. Frozen sources: the shelf at
   `.fractal/main.collatz.g1/tmp/frozen_sources/` (SHA-verified against
   the row's committed `evidence/assets/SHA256SUMS` at 3.4 MANAGE), or
   refetch-by-pin. Two card annotations must ride the minted card: the
   tight 21/10 bracket at B = 1 (margin ≈ 0.0014); (B.3)'s displayed
   constant is the n <= 7 instantiation.
2. **The moving-threshold bridge-height law** (import-conditional on
   row 1 — audit AFTER row 1's verdict; the u = 1 face is import-free
   via L328).
3. **The first-attainer financing law** (adopted onto
   record_financing_map at 3.4, custody this front's; three same-chain
   passes, zero outside passes; the two repairs — tie priority, Q > 0
   clipping — are part of the statement to audit).
4. **The NBT trio** (the L579-ladder lead
   nonincreasing_bank_tail_exclusion: NBT proved tier-0 own-chain,
   NBT-F proved, NBT-Q candidate proof with one same-chain non-author
   pass + the 3.4 REVIEW audit; consumed rows L328/L379/L29/L577;
   controls green at three seats).
5. **The saturated flat family** (proved tier-0 on the door, zero
   outside passes; the walling brick of the CGN dead class — weighted
   heavy: the door's obstruction record leans on it).
6. **R-1/R-2 and the C1/R0/R1/R2 pool** (door-text objects from 3.2 to
   3.3; mint what the id grant covers, dockets of 4–6 rows each — if
   the mint wave exceeds six rows, this spec splits into two stewards
   at $150 each, priced separately at that PLAN).

## Freeze procedure (docket #1's pattern, verbatim in kind)

At commissioning: commit the claim-bearing surface mid-iteration (the
MANAGE freeze commit), record the freeze pin in the steward's NODE.md
and the commissioning radio, and hand the steward the pin — its REPORT
verdicts bind to the pin, and REVIEW's fingerprint may lawfully differ
from COMMIT's re-run for this reason (bytes identical, the record
says so).

## Profile (docket #1's, re-used)

Blind + `--no-sync --local`, shape 0/0/0 (`--max-descendants=0`), scope
math, `--step-timeout 2h` on EXECUTE (never under 30m), `--max-cost
150`, `--max-iter-cost 75`. Seed from the steward template of
`wiki/nodes/steward/` with fills only; byte-diff every deployed step
file against its canonical fence (fills-only divergence); codex wiring
checked (`.codex/math_prompt.md` byte-identical to the
codex_math_instructions fence; `model_instructions_file` above the
first `[section]` in config.toml); NODE.md carries the
commit-authorization sentence, completion requirements, and the
foundations pointer block; both fleet terms copied in. Run the
captain's spawn gate (`scripts/spawn_check.sh <child-branch> <profile>`,
38FCC845) before `node start`; read `local: true` and the armed cap
back from the child's config.json between init and start.
