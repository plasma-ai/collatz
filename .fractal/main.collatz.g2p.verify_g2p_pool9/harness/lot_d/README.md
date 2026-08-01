# Lot (d) independent repair-fidelity leg

From the repository root, run:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_d/repair_fidelity.py
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_d/repair_fidelity.py --tamper
```

The first command exits 0 after fetching the frozen `d89c1ec9...` bytes itself.
It parses the repaired wrapper with Python's AST, scans the repaired Markdown
citations in reverse from the current-pin text, recomputes both rule-family
hashes and inventories, tests whether the recorded PDF resolves, and reads the
keeper's embedded pin. It is structurally disjoint from the author wrapper and
the adopted keeper: neither author leg performs this current-pin reverse
fidelity map, and the checker imports or executes none of their code.

The `--tamper` command changes a real checked token in compact rule 0 while
leaving the embedded digest fixed. It must print the named SHA-256 discrepancy
and exit 1. Thus the leg has a failing input and is not decoration.

All decisions use byte strings, arbitrary-precision integer counts, exact JSON
membership, AST structure, and SHA-256. No floating-point value enters a
verdict.
