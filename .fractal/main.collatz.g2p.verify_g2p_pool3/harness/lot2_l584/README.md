# Lot 2 — L584 independent harness

All verifier computations use Python integers and `fractions.Fraction` only.
No leg imports or line-ports the frozen author code, and no claim decision uses
floating point. Each script first checks the frozen L584 card's Git blob at
`bfee10d38d829b5326df0e757213070aea9bde8d`.

Run from the repository root with the bounded commands:

```sh
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l584/bin/python \
  sh .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot2_l584/rerun_author.sh .

.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l584/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot2_l584/leg_a_plateau.py \
  --root . --max-h 1054

.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l584/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot2_l584/leg_b_ladder_ineq.py \
  --root . --max-h 301994 --ln2-terms 32

.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l584/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot2_l584/leg_c_values.py \
  --root . --max-factor-h 84 --scan-limit 30000 \
  --carry-length 24 --max-reverse-h 1054
```

The venv is node-local and has no third-party packages (`pip freeze` is empty);
the scripts also run with a compatible standard-library Python directly.

Structural disjointness:

- `rerun_author.sh` is the baseline only. It extracts the committed bytes into
  a fresh temporary directory and runs the four author legs; it is not counted
  as an independent reproduction.
- `leg_a_plateau.py` recomputes every `e(n)` independently by binary search on
  `3^j <= 2^n` and scans Hamming defects letter by letter. The author advances
  powers incrementally and uses packed XOR/popcount.
- `leg_b_ladder_ineq.py` discovers the continued-fraction ladder as direction
  changes in a Stern--Brocot walk. The author starts from a typed ladder and
  certifies it by alternation/determinants/recursion. The `ln 2` comparison here
  uses a rational series enclosure, not the author's decimal lower surrogate.
- `leg_c_values.py` enumerates the complete finite Sturmian factor language
  (`n+1` factors), rather than sampling six Decimal intercepts, and solves
  parity residues backwards from the terminal class rather than lifting starts
  forwards. It is the refutation carrier: the three displayed “windows”
  `312/2672/126792` equal `Lambda+N`, not the `Lambda` defined and used by
  Theorem U and U-prime.

Every leg names a mutation that makes it fail. Leg A flips the mid-cell offset;
Leg B raises the guaranteed ceiling by one at the first boundary; Leg C
replaces the recurrence length `Lambda` by `N` and prints an avoiding factor.
