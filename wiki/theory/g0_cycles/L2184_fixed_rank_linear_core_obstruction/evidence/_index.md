---
name: theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/evidence
desc: >-
  Exact finite instances of fixed-prefix failure, constant and zero forms,
  the outside-prefix pair repair, and the literal integer controls.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/evidence

[[theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/_index|..]]

[[theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/evidence/main.py
```

The entry point contains the six-run inputs as exact run lengths. It
reconstructs every rational row, checks the actual ranked prefixes and
the endpoint valuations, and exhausts the indicated finite forms.
The literal cases are:

| Ranks and forms | F,H,K,E | Least nonzero core on the prefix |
| --- | --- | --- |
| Six ranks, every two-minus-two form | 7,5,306,485 | Strictly between 3 and 4 |
| Eight ranks, every two-minus-two form | 10,7,15601,24727 | Strictly between 12 and 13 |
| Three ranks, all nonzero vectors with coefficient norm at most 12 | 6,4,306,485 | At least 1 |

In the last case there are 2624 coefficient vectors. The two zero
forms are opposite multiples of (-7,3,2) on ranks (a,x_(-1),x_1),
and (-3,0,2) has value one. Thus neither constant nor zero forms
are silently discarded. Each case also has the explicit rejecting
pair at the start of its middle exponent-one run, outside its selected
prefix. Six literal integer controls retain all nonzero four-value
cores at least one.

The additional input `assets/irregular.json` is a 306-state word with
irregular middle portions. The evidence checks all 46665 pairs and all
six-rank four-value tests survive, while the specified twelve-rank tuple
has core between 3/100 and 4/100. It also checks the exact common-past
and common-future valuation formula on every pair. This finite repair
test is separate from the uniform fixed-prefix construction.

Runtime is a few seconds and memory below 256 MiB. All comparisons
are exact integers or fractions. The finite checks calibrate the
construction; the all-fixed-family quantifier is supplied by the
separate noncomputational proof, not by this census or a cached result.

`assets/README.md` describes the files in `assets/`.
