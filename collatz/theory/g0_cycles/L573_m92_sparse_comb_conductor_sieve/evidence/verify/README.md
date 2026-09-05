---
name: theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/README
title: L573 independent verifier
desc: Rerun instructions for the independent L573 verifier -- the harness audits a frozen commit, imports no author code in its independent legs, runs the real legs plus every planted negative control, exhibits the statement-surface attack, and re-runs the frozen author evidence from committed bytes.
tags: []
sources: []
created: 2026-07-30T13:12:38Z
updated: 2026-09-05T00:54:50Z
---

# L573 independent verifier

This harness independently audits frozen commit
`cc80536bce517002b68f5ef7319a0ccdbaa940da`, claim L573. It imports no author
code in its independent legs.

Run the real independent legs:

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/main.py --repo-root . --out-dir /tmp/l573-independent
```

Run the same legs and demonstrate every planted negative control:

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/main.py --repo-root . --out-dir /tmp/l573-controls --controls
```

Exhibit the frozen proof/evidence method mismatch, then demonstrate its
corrected-text control:

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/statement_surface_attack.py --repo-root .
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/statement_surface_attack.py --repo-root . --controls
```

Run the independent legs, then extract and rerun the frozen author's evidence
from committed bytes into a separate directory:

```sh
python3 collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/main.py --repo-root . \
  --out-dir /tmp/l573-independent-with-author \
  --author-evidence --author-out-dir /tmp/l573-author
```

The principal disjoint route exhausts the single forward orbit
`1,z,z^2,...,z^(p-2)` into an array indexed by residues, then obtains each of
the 337,650 exceptional exponents by direct lookup. It uses a closed geometric
formula for each `D_h`. This shares neither the author's per-target BSGS
algorithm nor its iterative 90-term `D_h` accumulation. Other legs use an
inverse-free integer run partition, exact small-cell enumeration, and
correctly-rounded Decimal logarithm/exponential values widened by explicit
one-ulp error bounds. All claim decisions are exact.

Expected peak memory is about 75 MiB (the complete forward-log array), and the
bounded loop has exactly 17,218,216 iterations. Typical runtime is under one
minute per invocation. The `--author-evidence` mode has a separate five-minute
subprocess timeout.
