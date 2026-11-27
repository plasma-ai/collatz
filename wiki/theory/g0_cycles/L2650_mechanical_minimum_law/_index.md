---
name: theory/g0_cycles/L2650_mechanical_minimum_law
desc: "A forcing-coprime mechanical minimum law fails even with separated normalized integer gaps."
tags: []
sources: []
id: L2650
statement: |
  Let b>0 be odd and coprime to 3. Among positive literal nonfixed
  3x+b cycles choose a globally least cycle by (primitive odd period K,
  maximum M). Let A be its exponent sum, m its minimum, and q the number
  of states with 2x<M. Suppose K<A<2K, M<8m, m/b>3, and b is coprime
  to every 2^n-3^t with 1<=t<K and 3^t<2^n<=(b+3)^t. Set
  h_i=floor(log_2(M/x_i)), Z_i=2^h_i*x_i. Suppose the successor of
  the increasingly sorted lifts is the rank rotation j -> j+(A-K)
  modulo K, and every ordinary gap between consecutive sorted lifts,
  including the cyclic gap 2Z_min-Z_max, is at least b. Then q<=4.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:13:17Z
---

# theory/g0_cycles/L2650_mechanical_minimum_law

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2650_mechanical_minimum_law/_refutation|_refutation]]: A forcing-coprime mechanical minimum law fails even with separated normalized integer gaps. Argument and scope.

***

The source hypotheses keep global original rank, every smaller-period
count cell, coprime totals, normalized minimum and normalized gap
separation. The exact counterexamples at forcings 39409 and 17021
satisfy all of them. A third control at forcing 272927 refutes the
version without the gap condition.

These are changed-forcing cycles. They refute the stated supplier,
not the ordinary cycle conjecture.

**Standing.** Author-recorded mathematics by Plasma AI, tier 0;
no independent review or Lean warrant. Read [_refutation.md](_refutation.md)
and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/_index|evidence contract specifies the exact inputs and complete finite checks]].

## Roadmap

The stated refutation is complete at author standing.
The [[research/g0_cycles/trace_integrality/ordinary_cofactor/_index|ordinary-source sketch keeps target selection and uniform return exclusion open]].
