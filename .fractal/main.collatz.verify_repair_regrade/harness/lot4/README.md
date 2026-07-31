# Lot 4 independent reproduction

The verifier constructs finite shortcut-parity cylinders from their dyadic
affine congruences.  It does not enumerate terminating odd-seed orbits as the
frozen `repetition_law.py` does.  It then checks all 90 pairs

`1 <= L <= 4`, `w in {0,1}^L`, and `2 <= j <= 4`,

including an exact-sharpness completion for every pair.  Separate exact checks
cover the shifted `110` law, the `P,Q` formal-member arithmetic, the integer
rate certificates, and the page's admitted gap-sum countercontrol.

Default rerun:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot4/verify.py
```

Red input, which must print a rejection and exit 1:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot4/verify.py --require-stronger
```

The red input asks for the false strengthening
`2^(L*j) | (x_L-x_0)`.  A failure to reject it invalidates this harness leg.
