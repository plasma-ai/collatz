# Lot 1 — unconditional corner m-floor

Run from the worktree root:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot1_corner_m_floor/run.sh
```

The runner re-extracts commit
`5204a79cc259b282121763f233f2bc7486dde708`, reproduces the author driver, and
runs four independent legs:

- `certified_floor.py`: rational enclosures for \(\log 2,\log 3\), the
  continued fraction, \(t_0\), and the \(F\)-to-\(\Theta\) floor chain, plus
  80- and 250-digit mpmath recomputations;
- `allocation_reproduction.py`: reverse Bellman allocation using explicit
  recurrence iteration (not the author’s closed-form cap primitive) and
  mpmath rather than Decimal;
- `slack_attack.py`: exact attack on the printed base-2 slack inequality,
  the missing climb-cap slack, and the \(\nu\)-split direction;
- `ingredient_scan.py`: executable/proof-section banned-input scan.

Every leg has a `--control` mode that is deliberately wrong. `run.sh` requires
each control to fail and prints `CONTROL_FLIP ... observed`. The author-driver
control mutates the pinned \(t_0\) literal in the temporary extraction and
likewise must fail.

The expected lot verdict is **refuted-as-stated**: the main \(m\ge 92\)
conclusion survives the independently repaired computation, but the printed
R2 logarithmic inequality is false and the displayed slack-free cap is not
implied by the recurrence as written.
