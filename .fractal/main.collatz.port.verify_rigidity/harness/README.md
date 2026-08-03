# Independent keyhole-rigidity verification harness

Run from the worktree root:

```sh
python3 .fractal/main.collatz.port.verify_rigidity/harness/run_all.py
```

The harness uses only Python's standard library.  All mathematical decisions
use integers or `fractions.Fraction`; no floating-point comparison occurs.
Each leg has a 300-second subprocess bound in `run_all.py`.

The aggregate runs every leg twice.  The ordinary run must exit zero.  Its
`--negative-control` run deliberately corrupts a load-bearing boundary or
identity and must exit nonzero; a surviving mutation fails the aggregate.
Each leg's module docstring names the corrupt input and the check expected to
fail.

The structurally disjoint reproduction leg is `leg_fiber_interval.py`.
The author's route enumerated every seed at fixed moduli and bucketed residue
tuples.  This leg instead solves

```text
h = floor(D R / 2^A),        r == -2^A h (mod D)
```

for `h`, then reconstructs the complete fiber from two exact ceiling
divisions.  It includes `A=11`, outside the author's fixed exhaustive moduli,
and a 149-bit endpoint probe.  A seed-table off-by-one, wraparound, or scan
truncation cannot be shared with this lattice/interval derivation.

`leg_chaining.py` also records the decisive C4 attack: noninjectivity of a
coordinate does not logically imply noninvariance of a predicate, and the
card supplies no witness or theorem establishing the asserted
“Collatz-truth is not invariant” step.

`leg_evidence_coverage.py` is the C7 killing exhibit.  It independently
extracts the frozen author bytes with `git archive` and AST-parses both
drivers.  It verifies that the sharp driver's purported whole-spine L**
omits five rungs in `main.py`'s pinned `SPINE`, and that the card's advertised
`evidence/main.py` rerun never invokes `question3_sharp.py`.
