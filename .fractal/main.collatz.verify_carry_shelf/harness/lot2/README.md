# Lot 2 independent harness

Run from the repository root:

```sh
python3 .fractal/main.collatz.verify_carry_shelf/harness/lot2/verify_lot2.py
```

The program uses only exact Python integers and `fractions.Fraction`.

## Structural disjointness

The frozen author driver advances shortcut orbits and certifies the fence
series with a termwise head through 12,000. This leg never expands an orbit
block. It iterates the autonomous anchor recurrence, verifies the cumulative
factorisation/cap by rational block algebra, and sums the fence word by dyadic
groups with a geometrically bounded group tail. The greedy decisions are
replayed as integer power comparisons, with the invariant inequalities proved
separately.

## Inputs that make legs fail

- The anchor-algebra leg prints the starting \((d,m)\), cumulative
  \((D,E)\), and exact rational values for a failed factorisation, cap,
  sandwich, or product expansion.
- The dyadic-series leg is the fixed fence word; it fails if the exact
  grouped head plus its certified group tail is not below \(31\).
- The removed-word sign leg prints the exact stage \((n,A,B)\) whose
  integer-power comparison fails.
- Cross-pairing an enclosure fails for the removed word at
  \(B=65536,q=2^{20}\): each falsely narrowed endpoint differs by \(1/16\).
- Inverting \(2^{-R}\) fails on the constant word \((d,g)=(2,1)\), changing the
  decaying ratio \(8/9\) to the growing ratio \(9/8\).
- The \(c=1/2\) band leg prints the first exact `(j,D,E)` outside the band;
  its static certificate legs fail on the displayed integer inequalities.
- Reading the \(c=2\) near-critical phrase as an all-\(j\) unit band fails at
  \(j=0\): \(R_0=0\) and \(2\log_2(2)=2\). The exact greedy word enters the
  band at \(j=66\), and the harness proves it stays there thereafter.
