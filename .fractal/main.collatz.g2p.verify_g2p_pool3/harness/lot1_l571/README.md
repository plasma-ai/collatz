# Lot 1 — L571 independent harness

All verdict paths use exact Python integers and `fractions.Fraction`; neither
script imports the author's evidence or uses floating point. Both scripts bind
themselves to the frozen Git blob at
`bfee10d38d829b5326df0e757213070aea9bde8d` before checking anything.

Run from the repository root:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot1_l571/predicate_census.py \
  --root . --max-k 6 --max-period-bits 20 \
  --max-scaling-s 6 --max-scaling-k 4

python3 .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot1_l571/reverse_word_affine.py \
  --root . --max-s 14 --depth 24 --max-k 12

python3 .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot1_l571/farkas_survival.py \
  --root . --max-k 12 --max-odd-modulus 31
```

The bounds are part of the commands. The first leg directly enumerates the
original valuation predicates over complete periods for every grid cell fitting
the declared `2^20` period cap; it never generates the claimed residue classes.
The second leg generates every binary word first and solves branch equations
backwards for its unique class, the opposite direction from the author's
forward start enumeration. It also attacks the affine identity at large
positive and negative starts and checks the invariant odd-label slices needed
when extending the four-family witness argument to a bounded odd residue
reader. The third leg checks the Farkas cancellations as formal integer
polynomials in `L = log_2(3)` and constructs the sign-sensitive positive CRT
slices that neutralize an arbitrary finite odd-residue endpoint table.

Structural disjointness: the author constructs/predicts residue classes and
enumerates forward orbits. `predicate_census.py` scans the defining predicates
without those classes; `reverse_word_affine.py` starts from words and solves
modular preimages backwards. A wrong class derivation in the author code cannot
force either verifier route to agree.

Each leg prints concrete mutations that it rejects. For the census leg these
are the erroneous compound parameter price `1/256` in place of the member price
`1/512`, and a dropped scaling factor. For the reverse leg they are an
all-ones-anchor sign flip and an affine-carry sign flip. Thus neither leg passes
independently of the audited claims. The Farkas leg deletes the load-bearing
EVEN3X1 recession row and confirms that the shifted-observable coefficient no
longer cancels.
