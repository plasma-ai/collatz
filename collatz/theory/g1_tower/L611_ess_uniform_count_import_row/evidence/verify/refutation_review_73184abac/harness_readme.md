---
name: theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review_73184abac/harness_readme
title: Run sheet of the reviewer's batch harness at 73184abac
desc: |
  The reviewer's run sheet for the structurally disjoint legs of the
  post-repair batch pinned at 73184abac, copied from git history and reduced
  on filing: the rerun of the filed L611 leg from this folder, the flags of the
  other legs, why each route shares no primitive with the author's, and the
  named failing inputs of every mutation. Only the L611 leg is filed beside
  it. Node name replaced by a role.
tags: []
sources: []
created: 2026-09-18T04:20:00Z
updated: 2026-09-18T04:20:00Z
---

# Run sheet of the reviewer's batch harness at 73184abac

***

**Provenance.** Copied from
`c5073f17c:.fractal/<the reviewer's node>/harness/README.md`. What the file
is: the reviewer's run sheet for the batch harness at subject revision
`73184abac139bc17170eb233fae1fc499986b086` -- one leg per row of the
post-repair batch. Only the L611 leg, `verify_l611_repair.py`, is filed in
this folder; the other legs are at the source commit, and the fresh author
reruns their commands took as inputs were never committed. `<the reviewer's
node>` replaces the node name in the source path above (the node whose
committed surface is the `.fractal/` estate at `c5073f17c`). Reduced on
filing per wiki/verification.md: the launch commands, which named the
reviewer's runtime folders and frozen extraction, are replaced by the four
commands that run the filed L611 leg and by the recorded flags of the other
legs; the harness's name for the reviewer is replaced by the role; the L611
leg's input sentence names the filed inputs. The reviewed subject, routes,
discriminating inputs and expected exit codes are unchanged.

***

# Verification harness of the commissioned batch

These programs are the reviewer's independent attack surface for L591,
L610, and the repaired rows that follow them. They use only Python's standard
library. Every mathematical decision in the arithmetic programs uses `int` or
`fractions.Fraction`.

The L591 arithmetic leg uses Darboux sums for the integral definition of the
logarithm and a positive exponential series.  This is disjoint from the
author's atanh-series logarithm implementation.  The surface leg reproduces
the two literal card/evidence contradictions found by the audit.

The L610 arithmetic leg generates hop tuples backwards from
`(d_prime, m_prime, g)` and separately reconstructs the standing saturation
families from source-bank parameters.  It does not discover hops by the
author's forward orbit walk or use the author's envelope routines.

The L611 repair leg authenticates and semantically reads the three source
carriers, recomputes the \(W=1\) exponent by repeated multiplication, and
generates the standing saturation family by closed-form anchor jumps. This is
structurally disjoint from the author's direct-power computation and forward
shortcut-orbit walk. It requires the `pdftotext -layout` files and authenticated
PDFs (in the filed copy, the three library-card PDFs and the text files
beside the leg).

The L612 repair leg compares the frozen card's literal carrier-standing
sentences directly with both frozen and filing-time ledger rows, then
independently rederives the repaired \(B_{K_\epsilon}\) scale and standing
boundary identities. This is disjoint from the author's raw-orbit, Gaussian
rank, and bit-mask enumeration route. Its green result is
`REFUTATION_REPRODUCED`, because the repaired card still describes L580 on the
wrong standing rung.

The L613 repair leg uses the incidence balance of an extremal linear word and
an exhaustive lexicographic scan at \(D=2,B=1\). It imports neither the
author's Hierholzer circuit nor the keeper's FKM Lyndon construction. The
balance invariant forces multiplicities \(DB+1,DB,\ldots,DB\), contradicting
the card and proof's claim that they may be equal for every \(D,B\geq1\).
Separate exact rational witnesses check the repaired even-\(M\) threshold,
while literal-card and closed-endpoint checks cover the repaired finite scope
and standing boundary family.

The L611 leg is filed beside this sheet. From the repository root, run:

```sh
python3 collatz/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review_73184abac/verify_l611_repair.py
python3 collatz/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review_73184abac/verify_l611_repair.py \
  --mutation seam-hidden
python3 collatz/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review_73184abac/verify_l611_repair.py \
  --mutation rank-off-by-one
python3 collatz/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review_73184abac/verify_l611_repair.py \
  --mutation carry-sign
```

The other legs' commands named the reviewer's runtime folders and are at the
source commit; their recorded flags were: `verify_l591_math.py` alone and
with `--mutation` `a4-sign`, `c2-independence`, `c3-lte`, `fixed-type`;
`audit_l591_surface.py --card <frozen L591 card> --evidence-json <fresh L591
author results>`; `verify_l610_inverse.py --max-dprime 8 --max-landing-m 63
--max-g 12 --saturation-max-n 256`, alone and with `--mutation carry-minus`;
`audit_l610_repair.py --card <frozen L610 card> --main-json <fresh L610
author results>`; `audit_l612_repair.py` alone and with `--mutation`
`reconcile-standing`, `shrink-modulus`, `carry-sign`; `audit_l613_repair.py`
alone and with `--mutation` `near-equal`, `old-even-threshold`,
`infinite-overreach`, `carry-sign`.

The four L591 mutation commands and the L610 `carry-minus` command must exit
1. The three L611 mutation commands must likewise exit 1: `seam-hidden`
removes the repaired disclosure, `rank-off-by-one` replaces \(r+1=4\) by 3
at \(W=1\), and `carry-sign` first fails at the boundary input
\(2^{64}-1\). Their printed first failures are the named inputs that prevent a
decorative green leg.

The L612 green command must exit 0 with `REFUTATION_REPRODUCED`.
`reconcile-standing` is the exact repaired input that removes the verdict
surface; `shrink-modulus` incorrectly substitutes \(B_1\) at
\(\epsilon=1\); and `carry-sign` first fails at \(2^{64}-1\). Each mutation
must exit 1 with `RESULT FAIL`.

The L613 green command must exit 0 with `REFUTATION_REPRODUCED`.
`near-equal` is the exact repair that replaces the false equal-multiplicity
sentence by the forced one-unit imbalance; `old-even-threshold` first fails at
the rational witness strictly between \(h^2\) and \((h+1/2)^2\) for \(M=2\);
`infinite-overreach` removes the repaired finite-only disclosure; and
`carry-sign` first fails at \(2^{64}-1\). Each mutation must exit 1 with
`RESULT FAIL`.
