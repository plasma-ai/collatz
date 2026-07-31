# Docket-7 wave-1 verification harness

These programs are the verify steward's independent attack surface for L591
and L610.  They use only Python's standard library.  Every mathematical
decision in the two arithmetic programs uses `int` or
`fractions.Fraction`.

The L591 arithmetic leg uses Darboux sums for the integral definition of the
logarithm and a positive exponential series.  This is disjoint from the
author's atanh-series logarithm implementation.  The surface leg reproduces
the two literal card/evidence contradictions found by the audit.

The L610 arithmetic leg generates hop tuples backwards from
`(d_prime, m_prime, g)` and separately reconstructs the standing saturation
families from source-bank parameters.  It does not discover hops by the
author's forward orbit walk or use the author's envelope routines.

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
```

The four L591 mutation commands and the L610 `carry-minus` command must exit
1.  Their printed first failures are the named inputs that prevent a
decorative green leg.
