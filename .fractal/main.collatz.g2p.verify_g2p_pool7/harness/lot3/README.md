# Lot 3 independent verification harness

All decision arithmetic is exact Python `int`/`Fraction` arithmetic. No
floating-point value enters a verdict. Searches are bounded explicitly on the
command line. The independent routes do not import or execute the pinned author
gate.

## Independent (T7) census

The author enumerates depth-2 position combinations, rejects imprimitive words,
and chooses minimum rotations; it evaluates `C_pi` by a forward deposit
recurrence and factors by Floyd rho. The independent leg instead directly
generates one aperiodic necklace per cyclic class by FKM prefix recursion,
evaluates `C_pi` by its explicit suffix sum, and splits composites with Brent's
batched-gcd rho. Primality is deterministic Miller--Rabin in its proved range
and complete-factor Lucas certification above it.

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.py --max-period 32 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover_L32.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover_L32.log
```

The shorter subtotal command is:

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.py --max-period 26 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.log
```

Failing input (count mutation):

```sh
/bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.py --max-period 15 --mutate-count > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_bad_count.log 2>&1; test "$?" -eq 1' && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_bad_count.log
```

## Independent no-exact rows

This leg contains no exact-walk implementation. It obtains
`ord_M(2^S)=ord_M(2)/gcd(ord_M(2),S)` directly and checks every finite-`r`
cardinality inequality at periods 27, 28, 29, and 31.

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_no_exact_rows.py --periods 27,28,29,31 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_no_exact_rows.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_no_exact_rows.log
```

Failing input (zero-exact mutation):

```sh
/bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_no_exact_rows.py --periods 27 --mutate-zero > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_no_exact.log 2>&1; test "$?" -eq 1' && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_no_exact.log
```

## Independent P1/splitting check

The author tests three modular-power instances and uses its factor/order
infrastructure. This leg independently sieves rational primes and exhaustively
counts the roots of `x^ell-3` in each finite field; agreement with the residue
criterion is checked prime by prime. Density observations are printed as exact
fractions and are not treated as a proof of Chebotarev.

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_p1_splitting.py --prime-bound 20000 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_p1_splitting.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_p1_splitting.log
```

Failing input (P1 conclusion mutation):

```sh
/bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_p1_splitting.py --prime-bound 100 --mutate-p1 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_p1_residue.log 2>&1; test "$?" -eq 1' && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_p1_residue.log
```

## Pinned author gate

`pinned/t7_main.py` was extracted from commit
`9b36b5b9bea603d9a4b19902368e6f029dd66905`, never from a working tree.
Its SHA-256 is
`2f228a11f10d457bd85be59dec80b3e6e4e887261ff5da3beeffce7bc8ba7e3e`.

```sh
/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/pinned/t7_main.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/author_t7_gate.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/author_t7_gate.log
```
