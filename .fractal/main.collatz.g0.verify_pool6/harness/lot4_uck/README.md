# Lot-4 uck cross-reading verification harness

This standard-library-only harness extracts the commissioned bytes from commit
`f5846e4a723a0204af3de740b1ea7deb75f726ec`. Candidate engines run only as
bounded subprocesses inside a temporary extraction.

The independent census is structurally disjoint:

- **Author:** parameter-first enumeration over
  `(m,k,h,kappa,eta,b0)`, literal word construction, then direct `rho`.
- **Verifier:** cell-first enumeration over `(K,A)`, solving the defect
  parameters from the cell and evaluating `rho` by the block identity without
  constructing a word.

Normal rerun from the repository root:

```sh
ulimit -t 180
PYTHONDONTWRITEBYTECODE=1 \
  .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/run_all.sh .
```

It prints four `PASS LEG` rows, `AUDIT_OUTCOME=REFUTED_AS_STATED`, and
`VERDICT=PASS`. Here pass means that the report's observations—including its
unsupported-claim witness—were reproduced, not that the frozen pair survived.

Each planted control changes one mathematical or dossier input and must print
exactly one named `FAIL LEG`, end `VERDICT=FAIL`, and exit 1:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/controls/diverge_conductor.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/controls/corrupt_output.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/controls/qualify_l328.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot4_uck/controls/promote_l618.py --root .
```

They respectively create a conductor-map divergence, corrupt a committed
result, replace the unsupported present-tense L328 closure with prospective
language, and synthesize a filing-time tier-1 L618 row. Each mutation flips
only its intended leg.
