# L581 principal-implication independent second-cycle harness

Scope is exactly L581's principal implication. The mechanical-word corollary
and every other first-cycle-refuted clause are excluded.

This standard-library runner uses new code and seed `58120260730`. It is
independent of the first-cycle `g2p verify_g2p_pool1 lot 1`: no first-cycle
seed, report, or code was read or imported. It is structurally disjoint from
the frozen primary evidence, using exponent-lattice paths with no integer
realizers, length-16 exhaustive enumeration, exact abstract case sequences,
and a separate direct-orbit index bridge.

Run from the repository root:

```sh
.fractal/main.collatz.verify_second_cycle/tmp/venv/bin/python \
  .fractal/main.collatz.verify_second_cycle/harness/lot3_l581/check.py \
  --exhaustive-length 16 --sample-count 37 --sample-length 193 \
  --seed 58120260730
```

The five printed mutation inputs must each make the runner exit nonzero.
