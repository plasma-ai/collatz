---
name: theory/g1_tower/L579_bounded_recycling_exclusion/evidence
desc: |
  Exact-integer verification of the exclusion's every leg: THEOREM U
  on 28,343 hops over a battery including the 2^N − 1/−3/−5
  saturation skeletons to N = 200, the LTE facts, the sparsity grid
  (139 types, 7 recurrent pairs, all green), in-vivo type
  recurrences, the depth-pinch certificates, the stretch scan against
  d*(G, M), and the bank telescope, with mutation controls.
tags: []
sources: []
created: 2026-07-29T14:30:41Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L579_bounded_recycling_exclusion/evidence

[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|..]]

[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/_index|verify/]]: The keeper harness of the independent verification wave whose
adversarial pass adjudicated the pre-repair statement
refuted-as-stated -- the literal ~0.42 asymptotics fail by integer
certificates and the counterinventory B = 1, G -> infinity -- while
sparsity, depth pinch, window exclusion, bounded-tail exclusion, and
the exact telescope survived; the repaired card consumed those
findings.

***

***

`main.py` recomputes the anchor stream from raw orbits and checks: the
hop identity on every hop; v_3(2^t − 1) to t = 2000 and
ord(2 mod 3^b) = 2·3^{b−1} to b = 7; the recurrence-sparsity bound on
every solution pair of every type in the grid mu, mu' <= 33, g <= 6,
a <= 64, b <= 40 and on every in-vivo same-type recurrence in the battery;
the depth-pinch integer certificates on every hop; the bounded-(g, m)
stretch scan with the computed thresholds d*(1,9) <= 17, d*(2,9) <= 28,
d*(3,27) <= 261; and the exact bank telescope with its f-bracket. Mutation
controls (reversed carry, LTE without the +1, the sparsity bound one power
of 3 stronger) must fail. Standard library/_index.md only, exact integers,
deterministic, seconds. Exit 0 = green.
