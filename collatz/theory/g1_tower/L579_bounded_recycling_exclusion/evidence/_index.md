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

[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/_index|verify/]]: The keeper harness of the independent verification pass whose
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
every solution pair of every type in the grid odd mu, mu' <= 33, g <= 6,
a <= 64, b <= 40 and on every in-vivo same-type recurrence in the battery;
the depth-pinch integer certificates on every hop; the certified uppers
d*(1,9) <= 17, d*(2,9) <= 28, d*(3,27) <= 261 computed with L3 < 8/5 and
pinned to the statement's displayed values; the bounded-(g, m) stretch
scan; and the exact bank telescope with its f-bracket. Four mutation
controls are exit-determining — reversed carry, LTE without the +1, the
sparsity bound one power of 3 stronger, and the cofactor law's carry
mutated to 2^g + 1 — each a check that fails the run when its mutation
does not fire; the two companion controls on neighboring rows' content
(the S7 A1 cap and N1(iv) budget) are recorded in the results only.
Standard library only, exact integers, deterministic, seconds. Exit 0 =
green.

The stretch-scan checks (`S6_no_violating_window_*`) are illustrative: the
longest bounded-(g, m) stretch in the battery is 3/3/9 hops at
(G, M) = (1,9)/(2,9)/(3,27) against the pigeonhole lengths P + 1 =
26/51/589, so no battery window reaches the length the exclusion speaks of
and these checks cannot fail on this battery. The exclusion is proved on
the claim page, not tested here; a planted threshold is caught by the d*
pin, not by the scan.

Newer leg. The three mutation checks `S1_mutation_carry_reversed_fires`,
`S2_mutation_lte_without_plus_one_fires` and
`S3_mutation_separation_one_power_stronger_fires`, the pin
`S6_d_star_certified_upper_*`, and `d_star`'s raise on an exhausted search
cap are newer than the rest of the program: earlier revisions recorded the
three mutation flags in the results without a check (the N3 control alone
determined the exit), reported d* without comparing it to the display, and
returned `None` on the cap. Reproducibility: the run exits 0 and prints
`ALL CHECKS PASS`; editing the program to force any one of the three
mutation flags to False, or to make `d_star` return 1, exits 1 with
`FAILURES:` naming that check.
