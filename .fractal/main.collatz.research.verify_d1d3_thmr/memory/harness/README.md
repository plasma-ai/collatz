---
name: harness/README
title: Independent two-lot verification harness
desc: |
  Runnable, structurally disjoint verification legs for the frozen D1-D3
  transport package and Theorem R docket.
tags: []
sources: []
created: 2026-07-29T19:03:28Z
updated: 2026-07-29T19:03:28Z
---

# Independent two-lot verification harness

Run from the repository root:

```sh
python3 -m venv .fractal/main.collatz.research.verify_d1d3_thmr/tmp/venv
.fractal/main.collatz.research.verify_d1d3_thmr/tmp/venv/bin/python -m pip \
  install --disable-pip-version-check --no-input \
  -r .fractal/main.collatz.research.verify_d1d3_thmr/memory/harness/requirements.txt
(
  ulimit -t 600
  .fractal/main.collatz.research.verify_d1d3_thmr/tmp/venv/bin/python \
    .fractal/main.collatz.research.verify_d1d3_thmr/memory/harness/main.py
)
```

The recorded run used Python 3.13.12, `mpmath==1.3.0`, and
`z3-solver==4.13.3.0`. Each component also has a standalone bounded command:

```sh
.fractal/main.collatz.research.verify_d1d3_thmr/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_d1d3_thmr/memory/harness/frozen_surface_audit.py

.fractal/main.collatz.research.verify_d1d3_thmr/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_d1d3_thmr/memory/harness/lot1_integer_orbits.py \
  --bound 1000000 --max-steps 20000 --germ-samples 2000 --path-length 100

.fractal/main.collatz.research.verify_d1d3_thmr/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_d1d3_thmr/memory/harness/lot2_independent.py \
  --smt-timeout-ms 30000 --dps 100 --resolvent-terms 40
```

## Arithmetic discipline

Lot 1 uses Python integers for every orbit and cycle operation and
`fractions.Fraction` for affine slopes, offsets, candidates, and holonomy.
There is no floating-point decision.

Lot 2 uses integers and `Fraction` for tree counts, masses, resolvent
pushforwards, and all displayed rational identities. Z3 receives only Boolean
incidence constraints and exact integer/rational linear arithmetic; every
solver call has a 30-second cap and any `unknown` result fails loudly. The only
floating computation is the analytic oscillatory witness in claim 2b:
`mpmath` runs at 100 decimal digits, and the six asserted signs have printed
absolute margins between approximately \(7.4\times10^{-4}\) and
\(2.1\times10^{-2}\), far above the working precision.

## Structural disjointness

**Frozen-surface audit.** This leg reads the two source files directly with
`git archive` at the freeze. It checks the lot-1 availability promise against
the pinned tree and mutation-tests the unasserted lot-2 N9 print in isolated
node-local scratch. It does not import or modify author code.

**Lot 1.** The author route starts with parity words, computes
\(\rho_w\), and solves for candidate bases. This leg starts with every integer
seed in \([-10^6,10^6]\), follows \(T_c\) forward, detects cycles by
visited-state membership, and reads a word only after a cycle is found.
Word-algebra candidate-generation and integer-orbit enumeration therefore do
not share an enumeration-direction bug. Germs are composed independently with
`Fraction`.

**Lot 2.** The author route builds property trees forward and evaluates the
bespoke bottom-up gauge recurrence, extracting its maximizing antichain; its
oscillation certificate uses rational Taylor enclosures. This leg generates
congruence levels directly from their residue formula, asks a generic SMT
solver for exact antichain and content certificates without implementing the
gauge recurrence, synthesizes the \(1,1,2,3,5,6\) family rather than importing
the author's tree, proves the caterpillar bound by a geometric series, and
evaluates the smooth witness from its `Ci`/`Si` primitive at high precision.
The tree generation, optimization primitive, construction source, and analytic
evaluation are all different.

## Inputs that make the legs fail

- Lot 1: changing a composite germ's endpoint to `endpoint + 1` violates the
  coboundary identity and is explicitly rejected; changing the expected cycle
  inventory or any candidate-base equation also trips an assertion.
- Lot 1's refutation attack: treating negation as preserving the marked
  positive end fails already on \(1\mapsto-1\).
- Lot 2 resolvent: duplicating the image mass of \(1\) destroys total-mass
  preservation and is explicitly rejected.
- Frozen lot 2 evidence: changing the printed resolvent norm denominator from
  `lambda-1` to `lambda+1` leaves the author sentinel green; this expected
  mutation survival is the decoration finding, and the surface-audit script
  fails if the mutant is rejected or the false line is not printed.
- Lot 2 antichains: inserting the root into either nontrivial witness creates
  an ancestor pair and is explicitly rejected.
- Lot 2 oscillation: the same routine asserts both `R > 2` and `R < 2` on
  separately constructed phase subsequences; swapping either label fails.
- Every solver result other than the expected `sat` or `unsat`, including
  timeout-produced `unknown`, raises immediately rather than returning a cap
  artifact as a certificate.
