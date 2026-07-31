# Lot 5 independent reproduction

The frozen evidence scans forward shortcut-orbit prefixes over seed ranges.
This verifier instead constructs every parity cylinder of lengths 1 through
12 directly from its dyadic affine congruences. It also exhausts finite
residue-class occupancies and subsets of distinct even integers, so the
counting and Lemma-Q controls do not depend on any orbit generator.

Default rerun:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/verify.py
```

Two red inputs must print a rejection and exit 1:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/verify.py --require-q-le-2
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/verify.py --expect-capped-kappa-exact
```

The first asks for a false constant replacement of Lemma Q's square-root
bound. The second asks the frozen `kappa_floor(2,10000)` cap artifact to equal
the exact floor. Failure to reject either input invalidates the harness.

The actual frozen routine can be probed (after the pinned archive has been
extracted) with:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/probe_frozen_cap.py \
  .fractal/main.collatz.verify_repair_regrade/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/main.py
```
