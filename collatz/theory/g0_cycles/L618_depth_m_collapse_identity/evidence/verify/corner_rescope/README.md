---
name: theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/README
title: L618 independent verification harness
desc: Rerun instructions and leg inventory for the batch subject-4 harness preserved for L618.
tags: []
sources: []
created: 2026-07-30T17:08:50Z
updated: 2026-09-05T00:54:50Z
---

# L618 independent verification harness

***

Run every command from the repository root. Claim bytes are read only from
frozen commit `42d65f4366d45736499f7c469a453643ab532b87`. The dependency leg's
dependency-standing input is the original verdict-time ledger at
`88a7966938475d1a5adb3c57bcbbafb88436a75a:math/lemmas.md`.

Prepare an isolated Python interpreter; there are no third-party dependencies:

```sh
python3 -m venv \
  tmp/venv
"tmp/venv/bin/python3" \
  --version
```

Set this shell helper:

```sh
L618_PY="$PWD/tmp/venv/bin/python3"
```

## Fifth-route mathematical attack

```sh
env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/mathematical_attack.py \
  --repo-root . \
  --out-dir \
  tmp/corner_rescope/l618/math_real

env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/mathematical_attack.py \
  --repo-root . \
  --out-dir \
  tmp/corner_rescope/l618/math_controls \
  --controls
```

This route imports no author or earlier batch's verifier code. It derives the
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
env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/surface_attack.py \
  --repo-root . \
  --out-dir \
  tmp/corner_rescope/l618/surface_real

env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/surface_attack.py \
  --repo-root . \
  --out-dir \
  tmp/corner_rescope/l618/surface_controls \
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
env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/author_reproduce.py \
  --repo-root . \
  --out-dir \
  tmp/corner_rescope/l618/author_real

env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/author_reproduce.py \
  --repo-root . \
  --out-dir \
  tmp/corner_rescope/l618/author_controls \
  --controls
```

The harness creates a fresh selective Git archive, executes the frozen author
entry point only as the object under test, requires exactly 16 PASS rows and
the terminal marker, and compares the regenerated `report.json` byte-for-byte
with the frozen file. It records the regenerated `python_version.txt` beside
the frozen one (Python 3.13.12) without comparing them: the interpreter
version is an environment fact, not a mathematical output, and `report.json`
carries the checked values. Controls reject a false count of 17 and a
one-byte report mutation.

## Verdict-time dependency check

```sh
env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/dependency_check.py \
  --repo-root . \
  --out-dir \
  tmp/corner_rescope/l618/dependency_real

env PYTHONDONTWRITEBYTECODE=1 "$L618_PY" -u \
  collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/corner_rescope/dependency_check.py \
  --repo-root . \
  --out-dir \
  tmp/corner_rescope/l618/dependency_controls \
  --controls
```

The real mode requires exactly `depends_on: [L372, L375]`, L372 at
`proved|1`, L375 at `proved|2`, no stale marker, and exact agreement with the
two frozen own-proof sites. Controls downgrade L372, open L375, and stale L372;
each must print `CONTROL FLIPPED`.
