---
name: theory/models_computation/L9545_bounded_guarded_queries/evidence
desc: "Complete bounded-query tests and paired periodic batching with finite exclusions through characteristic length 665."
tags: []
sources: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9545_bounded_guarded_queries/evidence

[[theory/models_computation/L9545_bounded_guarded_queries/_index|..]]

[[theory/models_computation/L9545_bounded_guarded_queries/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9545_bounded_guarded_queries/evidence/main.py
```

The full check performs 447888 bounded source/image queries over every
word of lengths one through six, comparing against complete direct native
replay. At each lower bound in a full coordinate period, it checks the
singleton interval, the interval ending just before the first admissible
point, the interval ending at that point and an additional bounded interval.
The paired $S_4S_4$ index is checked against an independent rowwise modular
successor on 170 deterministic random and period-boundary queries.

The base index keeps 2187 rows for each child instead of 4782969 composite
rows. Source and image phase universes have sizes 531441 and 524288.
The helper uses exact Python integers and the repository's `gmpy2` integer
bitsets. It imports only the retained native arithmetic helper under
`wiki/theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/util/`.
All inputs are literal formulas in `main.py`; no scratch files or cached
success are used.

The finite word queries reproduce:

| Word | Source interval | Result |
|---|---|---|
| $S_5$ | $[1,90842732]$ | Empty |
| $S_5$ | $[1,90842733]$ | Least pair $(90842733,91890045)$ |
| $S_6$ | $[1,90842733]$ | Least pair $(90842733,90653238)$ |
| $S_5^2,S_6^2,S_7,S_8,BS_8$ | $[1,2^{30}]$ | Empty for each word |

The initial $B$ is a separate concatenation node. No empty result is
inferred from a query cap; exhaustion is an exception and causes a failed
obligation. A deliberately zero cap checks that distinction. Successful
cases use at most 100000 query calls and 1000000 intersection jumps.
The exclusions at 306 and 665 inherit the $S_6^2$ prefix; they provide no
new transition gain. The standard-square floors $>2^{32}$ retained beside
L9536 are stronger than these $2^{30}$ representation tests.

Expected output is three successful checks, ordinarily within a minute.
`--quick` reduces complete words to lengths through four and runs only
the first three characteristic queries; it still checks all 170 periodic
successors. Failures remain nonzero under `python -O`. The asymptotic
floor induction and any uniform complexity bound remain open.
