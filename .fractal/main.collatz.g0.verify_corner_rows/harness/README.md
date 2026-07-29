# Corner-row independent verifier

This preserved harness audits the frozen L575/L573/L574 lot at commit
`92e35f094817736fc7c8477bb1625e92b324b4b0`.  It uses only Python integer
arithmetic and `fractions.Fraction`; no binary floating point or library
transcendental enters a certifying comparison.

Verified interpreter: CPython 3.13.12.  The code requires CPython 3.11 or
newer and checks that requirement at startup.

From the repository root, rerun the whole bounded suite with:

```sh
PY="$(command -v python3)" &&
(ulimit -t 1200; "$PY" \
  .fractal/main.collatz.g0.verify_corner_rows/harness/run_all.py)
```

Individual bounded legs:

```sh
PY="$(command -v python3)"
(ulimit -t 60; "$PY" \
  .fractal/main.collatz.g0.verify_corner_rows/harness/l575/check.py)
(ulimit -t 1200; "$PY" \
  .fractal/main.collatz.g0.verify_corner_rows/harness/l573/check.py)
(ulimit -t 60; "$PY" \
  .fractal/main.collatz.g0.verify_corner_rows/harness/l574/check.py)
```

## Structural disjointness

- **L575:** the author searches caps by incrementing exponents and uses sampled
  orbit checks.  This leg computes every displayed cap directly from integer
  bit lengths, derives the sparse-comb count in closed form, and tests the
  omitted valuation domain with an explicit cell counterexample.
- **L573:** the author finds 337,650 residue classes by baby-step/giant-step
  and counts the family in nested `(h,t)` loops.  This leg constructs the
  complete forward logarithm permutation of all 17,218,216 nonzero residues
  (about 69 MB in a packed signed-int array), looks up every target in that
  independently generated table, and derives the family count by a closed
  arithmetic-series formula.  A BSGS collision/table bug and a forward-orbit
  permutation bug are different bug classes.
- **L574:** the author turns a necessary first-level liveness cap into an
  inventory and never tests it.  This leg enumerates in reverse
  `(t',t)` order and applies a sufficient *non-liveness* upper bound to every
  pair, using both the coarse exact bound `T < 2^74` and the certified sharp
  integer upper bound.

## Inputs that make the legs fail

- L575 fails if the alleged counterexample starts inside the proof's missing
  domain restriction (for example replace `n=7` by `n=1`), or if any pinned
  cap/count differs from the independently recomputed value.
- L573 fails if `p`, `K`, `A`, the sparse-comb ranges, any modular coefficient,
  any expected residue/count total, or the `(2,2,16)` tail inequality is
  changed.  Replacing the false consequence by “every **exceptional**
  progression lies in its base interval” also makes the counterexample no
  longer target the amended statement.
- L574 fails if `(28,400)` is removed from the claimed live inventory, if the
  liveness threshold/window constants change enough to reverse its exact upper
  comparison, or if the pinned 10,395 count is replaced by a correctly
  filtered inventory.

Exit 0 means the harness reproduced the surviving constants and verified the
three reported statement-level defects.  It does **not** mean the pinned claims
survived; the counterexample checks are expected to pass precisely when the
pinned statements are false.
