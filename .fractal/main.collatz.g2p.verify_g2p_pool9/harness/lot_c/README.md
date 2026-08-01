# Lot (c) independent harness

Both legs use Python standard-library integer arithmetic only.  There are no
floating-point verdict comparisons and no third-party dependencies.

## C1: anchor transport

The author groups exhaustive records by coordinate and then minimises lifts
backwards from each target offset.  This leg instead enumerates unordered
licensed-label pairs directly, derives the finite offset ceiling from the
collision inequality, and generates every budget-reachable offset *forward*
from each label.  It also checks the ambient coordinate identity on deterministic
boundary/LCG samples and exhibits a licensed-record counterexample to the
page's cross-rung iff.

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c1_independent.py
```

Failing input (deliberately corrupts the expected base collision count):

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c1_independent.py --tamper
```

## C2: pd predecessor closure

The author uses backward recursion with relaxation around a detected terminal
cycle, principally on seeds divisible by 3.  This leg uses a disjoint family of
odd nonmultiples of 3 and evaluates `D3(t)` directly as a forward maximum.  The
infinite 1-2 tail is closed analytically, and caps fail loudly.

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c2_forward_definition.py --seed-max 5001 --orbit-cap 10000
```

Failing input:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c2_forward_definition.py --seed-max 5001 --orbit-cap 10000 --tamper
```

The normal legs must end in `RESULT GREEN`; each tamper leg must end in
`RESULT RED` and exit nonzero.
