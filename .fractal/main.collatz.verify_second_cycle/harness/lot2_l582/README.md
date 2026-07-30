# L582 independent second-cycle harness

This standard-library runner uses new code and seed `58220260730`. It is
independent of the first-cycle `verify_g2p_pool2` docket: no first-cycle seed,
report, or code was read or imported.

It is structurally disjoint from the frozen claim evidence. The artifact walks
all exponents to obtain each discrete logarithm; this runner lifts the
logarithm uniquely through successive powers of three, exhausts both directions
of the word/residue equivalence, and directly recomputes D3 maxima through the
first visit to the terminal cycle.

Run from the repository root:

```sh
.fractal/main.collatz.verify_second_cycle/tmp/venv/bin/python \
  .fractal/main.collatz.verify_second_cycle/harness/lot2_l582/check.py \
  --max-length 10 --max-order-ones 64 --sample-count 29 \
  --seed 58220260730
```

The runner prints four failing inputs. Each is an executed mutation target and
must make the script exit nonzero.
