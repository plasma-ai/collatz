# Lot 6: carry-collapse wall audit

Run from the worktree root:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot6_carry_collapse_wall/run.sh
```

The runner extracts commit
`5204a79cc259b282121763f233f2bc7486dde708`, reruns both author engines and
all nine controls actually implemented by those engines, and then runs six
auditor-owned legs:

- `algebra_audit.py`: formal-word generation rather than q-cycle discovery;
  it checks the carry and bilinear identities, the 2-adic decoder, the fixed
  coupling unit, the one-sided kill wording, and the terminal-cylinder exhibit.
- `numeric_audit.py`: exact rational power-series enclosures, using the
  positive `-log(1-t)` series rather than the author's atanh brackets. It
  certifies the Delta and entropy inequalities and proves that the advertised
  `c*+1` control does **not** falsify the actual displayed size inequality.
- `profile_audit.py`: parses both JSON profiles independently, checks the cell
  totals, suffix, strict proper-prefix drift numerator, normalized sums, window
  placement, R1 inequalities, and the profile-limited interior pricing.
- `coverage_audit.py`: independently discovers the bounded q-shortcut cycles
  and exposes the author's 900-factor cap: 3,258,446 checked pairs versus
  5,980,768 pairs in the advertised full factor inventory.
- `surface_audit.py`: checks the control inventory, rerun filename, polynomial
  quantifier, cylinder iff, and the degree-2 equality witness directly against
  extracted page/source bytes.
- `dependency_audit.py`: compares the frozen and sole sanctioned live
  ledger rows for L2, L229, and L526 and rejects stale or insufficient
  load-bearing standing.

All arithmetic is standard-library integer, `Fraction`, or two-precision
`Decimal`. The runner demonstrates controls for the entropy threshold, Delta
bracket exponent, kill-gate direction, profile numerator, page prose, and
factor-pair cap. Every control must make its coupled leg return nonzero.
