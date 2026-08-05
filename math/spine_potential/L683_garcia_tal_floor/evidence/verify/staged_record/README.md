---
name: spine_potential/L683_garcia_tal_floor/evidence/verify/staged_record/README
title: RESOLVE 70.6 — staged L683 filing package (Tier 0 throughout)
desc: Staged L683 filing-package README (RESOLVE 70.6, tier-0 author record), part of the fidelity audit's permitted author record.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-08-05T01:06:43Z
---

# RESOLVE 70.6 — staged L683 filing package (Tier 0 throughout)

Everything here is Tier 0, author-recorded. This seat writes no tracked path;
REVIEW holds the filing pen. Nothing asserts tier 2 — the triple is the
kernel half only; the non-author fidelity audit is root-commissioned and has
not run. Report language: "kernel triple landed", never "tier 2"; no priority
claim ("first formalization" is unverified); the SCOPE line rides every
report: `GarciaTalFloor`'s hypothesis (a divergent positive orbit) is
satisfied by no known `n`; nothing here bears on the conjecture itself.

## Adjudications (this seat's charge, per plan §6)

1. **Landing byte-set: land the FIXED set** at
   `tmp/resolve/scratch/landing_fixed/candidate/Collatz/SpinePotential/L683_GarciaTalFloor/`
   → `lean/Collatz/SpinePotential/L683_GarciaTalFloor/` (placement as
   CONVERGE §3a adjudicated; collision sweep §3b clean, reconfirmed by this
   seat's gate). The fixed set repairs the refuted "independent routes"
   doc comments in `Proof.lean` + `Fidelity.lean`; comment-stripped equality
   with the canonical set is machine-proven
   (`landing/…/comment_only_proof.log`), and a fourth full gate ran on the
   fixed bytes (`landing_fixed/gate_run/` — check its VERDICT/logs before
   installing). Fallback: the canonical set (three prior gates) with this
   correspondence note as the correction of record. Either way, install the
   byte-set the gates proved — regenerate `Manifest.json` via
   `lake exe audit --emit`, never hand-edit.
2. **CONVERGE Draft 1 (the `lean:` pin): KEEP.** One line,
   `lean: Collatz.L683.claim`, after `tier:` in the page frontmatter, tier
   cell untouched, `tools ledger` regen after (grant `51FAA0B7` conditions).
3. **CONVERGE Draft 3 (independence-sentence repair): KEEP, superseded** —
   folded into `statement_correspondence.md` here, which replaces the
   attack's note wholesale (do not stage the attack's note).
4. **CONVERGE Draft 4 (quantitative-scope sentence): AMENDED** — CONVERGE's
   census-route numbers re-verified by this seat, but its "consumers do not
   get an explicit bound" was too strong: the dyadic packaging's
   `finiteSum_le_floorBound cvg_gt6Dyadic` bounds every partial sum by
   `floorBound`, closed form `29 + 2·1600 + 6·160000 = 963229`. The staged
   note carries the amended, precise version.
5. **CONVERGE §3c (plain-namespace hygiene): KEEP AS-IS for this landing,
   non-blocking.** Renaming now would break verified-byte custody for zero
   mathematical gain; no fully-qualified collision exists at HEAD
   (machine-checked twice). Recommend REVIEW fold a standing hygiene note
   (promote the nine generic names to `Collatz/Core` in a future
   core-refactor iteration) into memory, and the flag rides the
   correspondence note's Integration section.

## Contents

- `statement_correspondence.md` — the repaired handoff note for the
  fidelity auditor (supersedes `tmp/attack/l683_statement_correspondence.md`;
  folds in CONVERGE Drafts 3+4 as adjudicated above, the four-gate
  verification record, the walk-coverage union, the axiom sweep, and the
  two byte-set custody story). Proposed tracked home:
  the kernel node's staged `l683_triple/` directory (or the name REVIEW
  adjudicates; `staged/l393/` is FROZEN and receives nothing).
- Byte digests: fixed set at
  `tmp/resolve/scratch/landing_fixed/FIXED_DIGESTS.sha256`; canonical set in
  `tmp/resolve/scratch/landing/copy_byte_equality.log` (both match
  CONVERGE's recorded digests and the attack originals).

## Runnable checks

```sh
# gate on the fixed bytes (already run; re-run to a NEW --out if desired)
bash tmp/resolve/scratch/landing_fixed/verify_l683_candidate.sh \
  --root "$PWD" --out tmp/resolve/scratch/landing_fixed/gate_rerun

# axiom sweep over all 120 new declarations (clone must be built)
cd tmp/resolve/scratch/landing/gate_run/lean && \
  lake env lean AttackProbes/ResolveAxiomSweep.lean

# comment-only-edit proof between the two byte-sets
#   (script inline in RESOLUTION.md §6a; log at
#    tmp/resolve/scratch/landing_fixed/comment_only_proof.log)
```
