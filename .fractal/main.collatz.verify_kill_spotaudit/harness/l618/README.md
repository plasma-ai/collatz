# L618 kill-audit harness

This standard-library-only leg audits the dependency-contract kill on L618's
frozen proof at pin `cc80536bce517002b68f5ef7319a0ccdbaa940da`.

Exact rerun from the repository root:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l618/kill_audit.py \
  --repo .
```

Named failing input:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l618/kill_audit.py \
  --repo . --mutation promote-l337
```

`promote-l337` changes the verdict-time L337 test input from tier 0 to tier 1.
It must print `FAIL verdict_ledger_tiers`,
`FAIL dependency_contract_failure`, and `RESULT FAIL`; a passing promoted
input would show that the leg does not watch the decisive part-(e) ground.

A second named failing input removes the explicit L337(N2) import:

```sh
python3 .fractal/main.collatz.verify_kill_spotaudit/harness/l618/kill_audit.py \
  --repo . --mutation remove-import
```

It must print `FAIL frozen_proof_imports_l337_n2`,
`FAIL dependency_contract_failure`, and `RESULT FAIL`.

The steward's route reconstructs the continued-fraction ladder, evaluates
large Böhm--Sontacchi numerators, recursively enumerates matching expansions,
and runs a local exact gcd algorithm. This leg instead performs a
three-commit textual join among the frozen proof, the report's pinned
verdict-time ledger, and the committed report. It evaluates none of the
mathematical identities and therefore cannot share the steward route's
continued-fraction, big-integer, matching-generation, or gcd bug classes.
