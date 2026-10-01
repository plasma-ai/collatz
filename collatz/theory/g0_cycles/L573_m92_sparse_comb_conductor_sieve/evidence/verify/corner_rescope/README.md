---
name: theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/README
title: L573 independent verification harness
desc: Rerun instructions and leg inventory for the batch subject-2 harness preserved for L573.
tags: []
sources: []
created: 2026-07-30T14:55:03Z
updated: 2026-09-05T00:54:50Z
---

# L573 independent verification harness

***

Run all commands from the repository root.  Every frozen read is extracted from
commit `42d65f4366d45736499f7c469a453643ab532b87` with `git archive`; no
author working-tree byte is read.

## Independent mathematical battery

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/verify.py \
  --repo-root . \
  --out-dir tmp/corner_rescope/l573/independent
```

The bounded inventories are 40,670 quotient-log entries and exactly 337,650
\((h,t)\) pairs.  The five real legs check:

1. a full-factor Pocklington certificate for \(p=17218217\), exact order of
   \(z=2/3\), and \(p\mid 2^A-3^K\);
2. the carry/crossing identity on a direct small-cell word and three large-cell
   residue probes;
3. all exceptional classes by subgroup discrete logs of orders \(8,53,40609\)
   followed by CRT;
4. \(\lfloor T\rfloor\) and all 25 base floors with rational directed series;
5. the exact tail threshold, family/candidate counts, cap boundaries, and
   exceptional/nonexceptional split.

This is structurally disjoint from the author's route.  The author solves
337,650 discrete logs separately by baby-step/giant-step and brackets \(T\)
with the \(1/3,1/5\) log decomposition.  This harness builds only three small
quotient tables, reconstructs every exponent by CRT, and uses
\(\log 3=2\operatorname{atanh}(1/2)\) with an explicit rational exponential
tail.  It imports and executes no author code.

Demonstrate a verdict-flipping input for every real leg:

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/verify.py \
  --repo-root . \
  --out-dir tmp/corner_rescope/l573/controls \
  --controls
```

The planted controls are \(z^2\) (nonprimitive), a moved 2-letter, a fake
low exception plus the false threshold 155, the wrong \(T\)-floor plus a
shrunk \(1/20\) base window, and a doubled tail majorant plus an off-by-one
family floor.  Each must print `CONTROL FLIPPED`; a control accepted by its
real predicate exits nonzero.

## Repaired proof-method surface

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/proof_surface_attack.py \
  --repo-root .
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/proof_surface_attack.py \
  --repo-root . --controls
```

The first command checks the repaired prime-cofactor sentence against the
frozen AST and the complete prime-divisor inventory of \(p-1\).  The control
restores the stale exhaustive-log wording and must reject it.

## Frozen author reproduction

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/author_reproduction.py \
  --repo-root . \
  --out-dir tmp/corner_rescope/l573/author
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/author_reproduction.py \
  --repo-root . \
  --out-dir tmp/corner_rescope/l573/author_controls \
  --controls
```

This leg runs the author program only as the object being reproduced.  It
compares its printed PASS rows with the static check-site inventory, requires
the final success marker, and checks the regenerated class table's SHA-256,
row count, and header.  Its controls plant a wrong PASS count and a corrupt
success marker; both must be rejected.

## Strict dependency attack

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/dependency_attack.py \
  --repo-root . --parent-branch 88a7966938475d1a5adb3c57bcbbafb88436a75a
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/dependency_attack.py \
  --repo-root . --parent-branch 88a7966938475d1a5adb3c57bcbbafb88436a75a --controls
```

The commands replay the dependency assessment against the recorded ledger at
`88a7966938475d1a5adb3c57bcbbafb88436a75a:math/lemmas.md`; no private
branch is required. The original audit read the then-current author ledger.
The real attack exits zero only when it exhibits both part-(e) failures—L575
below tier 1 in that ledger and subject 1 not passing this batch. Its control
substitutes a tier-1, `refutation-failed` L575; that input must clear the
same predicate and print `CONTROL FLIPPED`. The checker's expected report
headings follow the retained report's batch vocabulary (`## Subject 1 —
L575`, `## Subject 2 — L573`), edited in step with the report under
convention 9; the current text is the reviewed text, and the subject
revision, paths and verdicts are unchanged.
