# Docket-7 verification harness

These programs are the verify steward's independent attack surface for L591,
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
PDFs preserved under `tmp/external_sources_l611/`.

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

From the repository root, after extracting the frozen pin at the path used by
this node and rerunning the L591 author evidence, run:

```sh
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l591_math.py
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l591_math.py --mutation a4-sign
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l591_math.py --mutation c2-independence
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l591_math.py --mutation c3-lte
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l591_math.py --mutation fixed-type
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l591_surface.py \
  --card .fractal/main.collatz.g1.verify_regrade_wave/tmp/pin/math/g1_tower/L591_linear_forms_import_row/_index.md \
  --evidence-json .fractal/main.collatz.g1.verify_regrade_wave/tmp/author_runs/L591_73_1/fresh_results.json
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l610_inverse.py \
  --max-dprime 8 --max-landing-m 63 --max-g 12 --saturation-max-n 256
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l610_inverse.py \
  --max-dprime 8 --max-landing-m 63 --max-g 12 --saturation-max-n 256 \
  --mutation carry-minus
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l610_repair.py \
  --card .fractal/main.collatz.g1.verify_regrade_wave/tmp/pin/math/g1_tower/L610_two_run_hop_ceiling/_index.md \
  --main-json .fractal/main.collatz.g1.verify_regrade_wave/tmp/author_runs/L610_73_1/fresh_main_results.json
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l611_repair.py
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l611_repair.py \
  --mutation seam-hidden
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l611_repair.py \
  --mutation rank-off-by-one
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/verify_l611_repair.py \
  --mutation carry-sign
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l612_repair.py
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l612_repair.py \
  --mutation reconcile-standing
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l612_repair.py \
  --mutation shrink-modulus
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l612_repair.py \
  --mutation carry-sign
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l613_repair.py
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l613_repair.py \
  --mutation near-equal
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l613_repair.py \
  --mutation old-even-threshold
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l613_repair.py \
  --mutation infinite-overreach
python3 .fractal/main.collatz.g1.verify_regrade_wave/harness/audit_l613_repair.py \
  --mutation carry-sign
```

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
