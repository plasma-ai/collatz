# Lot 4: independent rung-transfer-break audit

All mathematical values are exact Python integers. No floating-point value is
used in a verdict predicate. The frozen author baseline is copied byte-for-byte
under `baseline/author/`; its wrapper re-extracts every file from commit
`bfee10d38d829b5326df0e757213070aea9bde8d`, verifies all five Git blobs, and
then runs the three author programs. The verifier legs use only the Python
standard library.

From the worktree root, rerun:

```sh
bash .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot4_rung_transfer_break/baseline/rerun_author.sh . .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_lot4/bin/python
.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_lot4/bin/python .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot4_rung_transfer_break/leg_a_algebraic_membership.py
.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_lot4/bin/python .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot4_rung_transfer_break/leg_b_recurrence_and_seam.py
```

`leg_a_algebraic_membership.py` is structurally disjoint from the author's
dictionary-intersection census: it eliminates both geometric sequences,
certifies the modular orders, verifies the unique forced shifts by modular
exponentiation, proves four nonmemberships by divisor projection, and counts
window overlap by interval arithmetic. Perturbing every forced shift by one is
its live failing mutation.

`leg_b_recurrence_and_seam.py` is structurally disjoint from the author's
transport-unit route: it generates the affine carry itself by a coupled
doubling recurrence, reduces only afterwards, and sweeps minima directly. It
checks the refutation witnesses, both circularity identities, the guarded
fragment, full-period carry minima, all scalar substitutions, anchor-perfect
lifts, alternate-ladder minimizer census, and twin seam. Deleting the
`sigma*2^t` term is its live failing mutation. It also exhibits the frozen
lead's false “within 1 of log2” onset clause at two exact cells.

The author programs are baseline targets only and do not count as independent
reproduction legs. In particular, `window_census.py` and most of
`adversarial.py` report values but have no expected-value failure assertions;
the independent legs above supply the missing falsifiable checks.
