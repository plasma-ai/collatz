---
name: theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/rerun
desc: "Portable L797 reviewer and grader keepers with thirteen false-input controls."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/rerun

Use Python 3.10 or later and only the standard library. From the repository
root:

```sh
python3 -I -S wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/independent.py
python3 -I -S -O wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/independent.py
python3 -I -S wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/grade_checks.py
python3 -I -S -O wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/grade_checks.py
```

Each command must exit zero. Normal and optimized mathematical output must
agree. The reviewer keeper reads only the retained input grammar and named
frozen source functions; it neither imports repository packages nor runs
author module bodies. The grader's three finite witnesses are embedded.

The reviewer keeper reconstructs 210 rational cases, 245,550 sign-run
checks, 227,274 relation checks, 510 depth periods, 510 source periods and
42 modular instances. It reconstructs the suffix omissions, all eight AC
choice geometries, and the exact minimum ratio over 108,043 positive
right-maximal sample runs. The grade keeper verifies three stated witnesses;
it does not independently establish the full sample minimum.

For each reviewer control `value`, `valuation`, `seed_constant`, `alpha`,
`pairs`, `splice`, `endpoint`, `coverage`, `copied_flip`, `slack`, run:

```sh
python3 -I -S -O wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/independent.py --control value
```

Replace `value` with each named control. Every such run must exit 1 and
name the false predicate. Apply the same requirement to the grader's
`endpoint`, `copied_flip`, and `slack` controls:

```sh
python3 -I -S -O wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/grade_checks.py --control endpoint
```

Exit zero on a control is failure. Explicit checks work under optimization.
The original reports and README specify all exact finite domains and
boundaries. No cached success result is read. The finite computations do
not replace any infinite proof, and rerunning them does not review later
changes to author programs.
