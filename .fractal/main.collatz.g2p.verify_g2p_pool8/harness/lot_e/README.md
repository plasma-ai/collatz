# Lot (e) harness

`independent_reverse_transfer.py` uses only exact Python integers.  Its seed
residue is discovered by high-bit-first two-lift trials against the actual
shortcut orbit, and its band representative uses a closed deposit sum.  The
frozen author paths instead use forward carry recurrences, modular-inverse
cylinder formulas, and endpoint-digit recurrences; the enumeration direction
and the two principal primitives are therefore structurally disjoint.

Rerun:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_e/independent_reverse_transfer.py --max-blocks 9
```

The left-shifted window input and the `x-1` sign-flip input printed by the run
are concrete failing inputs.  A leg that could not find either witness exits
nonzero.
