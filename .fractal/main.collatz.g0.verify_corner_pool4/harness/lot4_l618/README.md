# L618 pool-4 independent harness

Run every command from the repository root. Claim bytes are read only from
frozen commit `42d65f4366d45736499f7c469a453643ab532b87`. The dependency leg's
only live-parent content read is
`git show main.collatz.g0:math/lemmas.md`.

The executed scratch interpreter printed Python 3.13.12. There are no
third-party dependencies:

```sh
python3 -m venv \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/venv
".fractal/main.collatz.g0.verify_corner_pool4/tmp/venv/bin/python3" \
  --version
```

Set this shell helper:

```sh
L618_PY="$PWD/.fractal/main.collatz.g0.verify_corner_pool4/tmp/venv/bin/python3"
```

## Fifth-route mathematical attack

```sh
timeout 300s env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot4_l618/mathematical_attack.py \
  --repo-root . \
  --out-dir \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/execute/lot4/math_real

timeout 300s env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot4_l618/mathematical_attack.py \
  --repo-root . \
  --out-dir \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/execute/lot4/math_controls \
  --controls
```

This route imports no author or pool-3 verifier code. It derives the
continued-fraction prefix from an exact rational enclosure of
\(\log 3/\log 2\), evaluates \(\rho\) right-to-left, constructs transfer
coefficients by \(2\times2\) matrices, generates path matchings by combinations
of nonadjacent edges, and computes the complete cross-conductor table by modular
arithmetic plus the independently re-derived divisor law. Fixed ranges are:
17 CF digits; all 91 pairs through \(j=13\); all 55 matching expansions through
\(j=10\); the uniform coefficient-one support induction through \(j=16\); and
all 136 cross-conductor pairs through \(j=16\).

The control mode rejects a false CF digit, determinant sign, two-power, edge
weight, duplicate monomial, universal-coprimality assertion, and bit count.

## Self-containment and reproducibility surface

```sh
timeout 60s env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot4_l618/surface_attack.py \
  --repo-root . \
  --out-dir \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/execute/lot4/surface_real

timeout 60s env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot4_l618/surface_attack.py \
  --repo-root . \
  --out-dir \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/execute/lot4/surface_controls \
  --controls
```

The real mode inventories every L337 mention and verifies the repaired local
Wronskian and divisor-law carriers. It then exhibits the verdict-bearing
surface: `_proof.md:24-28` claims three independent implementations, whereas
the complete frozen claim tree preserves only two four-clause programs. Its
third Python program explicitly belongs to the open size-law lead and lacks
the \(\rho\), transfer-determinant, and matching carriers. Controls replace
the count by accurate wording, plant a load-bearing L337 import, and plant an
L337 dependency; every mutation flips its respective predicate.

## Frozen author reproduction

```sh
timeout 180s env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot4_l618/author_reproduce.py \
  --repo-root . \
  --out-dir \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/execute/lot4/author_real

timeout 180s env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot4_l618/author_reproduce.py \
  --repo-root . \
  --out-dir \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/execute/lot4/author_controls \
  --controls
```

The harness creates a fresh selective Git archive, executes the frozen author
entry point only as the object under test, requires exactly 16 PASS rows and
the terminal marker, and compares regenerated output byte-for-byte. Controls
reject a false count of 17 and a one-byte report mutation.

## Verdict-time dependency check

```sh
timeout 60s env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot4_l618/dependency_check.py \
  --repo-root . \
  --out-dir \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/execute/lot4/dependency_real

timeout 60s env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot4_l618/dependency_check.py \
  --repo-root . \
  --out-dir \
  .fractal/main.collatz.g0.verify_corner_pool4/tmp/execute/lot4/dependency_controls \
  --controls
```

The real mode requires exactly `depends_on: [L372, L375]`, L372 at
`proved|1`, L375 at `proved|2`, no stale marker, and exact agreement with the
two frozen own-proof sites. Controls downgrade L372, open L375, and stale L372;
each must print `CONTROL FLIPPED`.
