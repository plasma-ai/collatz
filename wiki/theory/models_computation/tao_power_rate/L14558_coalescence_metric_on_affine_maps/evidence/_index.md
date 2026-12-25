---
name: theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/evidence
desc: |
  Complete enumeration of binary residues checks the triangle
  property, the quotient pair, right composition and the
  one-step relations at every date through 12, and the exact
  mean gap of one pair at date 16. Seeded estimates of seven
  constants are printed and not checked.
tags: []
sources: []
created: 2026-12-24T07:08:48Z
updated: 2026-12-24T09:24:30Z
---

# theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/evidence

[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|..]]

[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/evidence/main.py
~~~

Allow three minutes. With `--quick` the dates stop at 9, the exact
mean is taken at date 12 and compared with $3/2$, and the run takes
a few seconds. The program uses Python integers and the repository
checker and needs no external data.

For two maps of the monoid it follows both shortcut paths from
every residue $u$ modulo $2^m$ and records the first date at which
the sites and the adjusted odd counts agree. It checks:

* agreement through date 8 depends on $u$ modulo $2^8$ only, for
  three pairs and three lifts;
* for all 210 ordered triples of a family of seven maps, agreement
  of two pairs at a date gives agreement of the third, and the
  failure counts are subadditive at every date;
* the failure counts satisfy the negative-type inequality with
  weights $(1,1,-1,-1)$ on every four of the seven maps and the
  pentagonal inequality with weights $(1,1,1,-1,-1)$ on every
  five, at every date;
* a pair of maps and its quotient pair have the same failure
  counts, and so do the two maps composed on the right with each
  of three further maps;
* the sums of the absolute count gap for the 75 pairs $(a,I)$
  with $0\le a\le3$, $|I|\le9$ and $(a,I)\ne(0,0)$ are even
  in $I$ at $a=0$ and agree at every date with a recursion from
  the one-step relations. The corresponding means are
  nondecreasing with date and at least $a$. For $a=0$ they are
  at least one at dates $j>\nu_2(I)$;
* the exact fair mean of the gap for the pair $(0,1)$ at date 16
  is $3473/2048$, which is at least $27/16$.

These are the finite-time forms of clauses (a), (b), (d) and (e).
The [[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_proof|proof]]
passes to the limits; the program does not. The last lines print
estimates of seven constants from seeded random runs of the pair
walk. It estimates the mean absolute gap by adding the mean number
of departures from a tie to the initial gap. This statistic and
the terminal absolute gap have equal expectations. The reported
standard error measures sampling error for the first statistic.
It does not account for truncation at a finite date. No check
reads these estimates.
