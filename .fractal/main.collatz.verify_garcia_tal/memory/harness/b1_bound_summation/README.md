---
name: harness/b1_bound_summation/README
title: B1 — exact GT(6) dyadic summation
desc: ...
tags: []
sources: []
created: 2026-07-30T02:02:04Z
updated: 2026-07-30T02:02:04Z
---

# B1 — exact GT(6) dyadic summation

From the worktree root, rerun:

```sh
python3 \
  .fractal/main.collatz.verify_garcia_tal/memory/harness/b1_bound_summation/check.py \
  --start-j 29 --partial-end 400 \
  | tee .fractal/main.collatz.verify_garcia_tal/memory/harness/b1_bound_summation/output.txt
```

This clean-checkout command uses only Python integers and `fractions.Fraction`;
there is no
floating-point value on a pass/fail path and no third-party dependency.
The frozen output in this dossier was generated under the scratch venv's
Python 3.13.12; because the script is standard-library-only, the command above
does not depend on that ignored venv.
It instantiates the dossier's proved explicit values
\(\delta _1=1/20,\delta _2=199/200\) and \(g(k)\leq3k^{199/200}\) for
\(k\geq2^{29}\). It pays for all earlier blocks by the trivial distinct-value
bound and majorizes the two algebraic geometric ratios by certified rational
ratios.

Expected last line:

```text
B1 VERDICT: convergent, with all pre-threshold blocks paid finitely
```

Failing inputs are explicit: `--delta2-num 200` is rejected because
\(\delta _2=1\) destroys the required power saving, and `--start-j 28` is
rejected because the dossier only establishes its explicit \(g\)-bound from
\(2^{29}\) onward. The smallest block \(j=0\) and the finite pre-threshold
family are printed explicitly.
