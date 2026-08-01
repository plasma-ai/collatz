# Lot (f) harness

`symbolic_boundary_and_ledger.py` uses exact Python integers.  It replaces the
author's large forward `(D,b)` sweeps with a complete symbolic quotient table
modulo `2^(e+1)` and computes fixed-origin representatives by a closed deposit
sum.  It also checks the T1 telescoping identities on every all-odd word within
the stated bound.

Rerun:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_f/symbolic_boundary_and_ledger.py --max-blocks 12
```

The printed pair `(1,2,1,1)` and `(1,2,2,2,1,1)` is a failing input for the
page's unqualified exact-successor-capital consequence inside its displayed
`d=1, psi>=3` twin-ride clause: the filed key is identical and both funded
successor rails equal 1, but the full successor capitals differ.
The printed charge-two witness is the failing input for the T1 ledger leg: an
exact ride drops three plus-rail bits, so the two-bit mutation is rejected.
