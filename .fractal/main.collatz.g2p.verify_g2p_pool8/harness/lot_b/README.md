# Lot (b) verifier harness

Both legs use only exact Python integers and `fractions.Fraction`; there is no
floating-point verdict arithmetic and no third-party dependency.  They were run
under the node-local CPython 3.13.12 virtual environment.

## Rerun

From the worktree root:

```sh
.fractal/main.collatz.g2p.verify_g2p_pool8/tmp/venv_stdlib/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_b/independent_split_census.py

.fractal/main.collatz.g2p.verify_g2p_pool8/tmp/venv_stdlib/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_b/boundary_audit.py
```

`independent_split_census.py` is structurally disjoint from the pinned author
leg.  The author iterates each odd exit in `B_j` and follows its orbit forward.
The verifier builds a finite reverse adjacency graph on all relevant odd
integers, starts at possible returns, and traverses predecessors back to exits.
The routes share only the defining Syracuse map, not enumeration direction or
orbit-generation primitive.  A filed HIGH weight changed from 578 to 577 is a
concrete failing input and is rejected in the built-in negative control.

`boundary_audit.py` attacks the exact LOW/HIGH equality boundary, rejects the
concrete `>` to `>=` mutation at `(j,c)=(50,34)`, checks the three summability
power balances, and treats the displayed finite decimal slopes as exact
rationals.  It exposes that the route's claimed exact equality
`1/1.5056439 - 1/1.50658 = 0.00041267` is false; the left side is
`468050000/1134186493431`.
