# Lot 4 independent verification harness

All verdict calculations use exact stdlib integers and `Fraction`. Searches are
bounded on the command line. The independent leg does not import or execute the
pinned author gate.

## Independent anchor-coordinate leg

The author enumerates Cartesian products of block letters and checks a forward
block recurrence. This leg instead enumerates every binary parity prefix that
starts odd and ends even through 20 letters, run-length decodes it into blocks,
solves both cylinder congruences by a handwritten extended-Euclid algorithm,
and executes the actual shortcut map on the resulting positive integers. A
fixed RNG seed adds 2,000 words of up to 40 blocks with `d,g` in `[1,12]`.

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/independent_anchor_coordinate.py --max-exhaustive-bits 20 --random-words 2000 --max-random-blocks 40 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/independent_anchor_coordinate.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/independent_anchor_coordinate.log
```

It checks 526,287 words, 2,662,854 block prefixes, and 10,501,048 parity
letters. The failing input corrupts the first block deposit by one:

```sh
/bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/independent_anchor_coordinate.py --max-exhaustive-bits 2 --random-words 0 --max-random-blocks 1 --mutate-deposit > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/mutation_deposit.log 2>&1; test "$?" -eq 1' && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/mutation_deposit.log
```

## Pinned author gate

`pinned/main.py` was extracted from commit
`9b36b5b9bea603d9a4b19902368e6f029dd66905`, never from a working tree.
Its SHA-256 is
`7ba6330370eb009b5b95a62eda68c9bd499e84476de11268c40d9fee0386c1f9`.

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/pinned/main.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/author_gate.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/author_gate.log
```
