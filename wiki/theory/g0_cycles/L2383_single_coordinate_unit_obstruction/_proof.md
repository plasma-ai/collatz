---
name: theory/g0_cycles/L2383_single_coordinate_unit_obstruction/_proof
desc: "A fixed period-17 source defeats every single-coordinate unit descent and every nonconjugating localized linear reconstruction. Argument and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2383_single_coordinate_unit_obstruction/_proof

***

Use the fixed word in the statement. Its totals are (17,27), Delta=5077565,
reduced denominator five, and minimum 187/5. Its fine clock has length 44
and half length 22. All data below are exact consequences of its literal
fixed-point formula.

For nonzero rational t, write J_6(t)=|t|*2^(-v_2(t))*3^(-v_3(t)).

First classify the entire target set with a proved finite bound. Scaling a
rational target of denominator dividing five by five produces an integer
3x+5 cycle. If its minimum is n and odd period k, then

```text
2^A = product_i (3+5/n_i) <= (3+5/n)^k,
A >= a0(k) = bit_length(3^k).
```

The largest integer n allowed by (3n+5)^k >= 2^a0(k)*n^k, for k=1,...,16,
is respectively

```text
5,5,28,13,159,28,17,59,28,159,45,28,78,40,159,59.
```

Each bound is verified by the inequality at n and its failure at n+1;
the ratio (3+5/n)^k decreases strictly. Consequently every eligible target
has an odd minimum in [15,159]. Iterate each odd seed in that interval
for at most 16 exact odd steps, and retain only returns to that seed with
no smaller phase. The complete list is (19,31,49), word (1,1,3), and
(23,37,29), word (1,2,2). This also covers ordinary targets, by scaling
them by five. The evidence implements this entire finite enumeration.

Over all 22 source coordinates the minimum J_6(N(S_j)) is 1151/5. Over
all coordinates of both eligible targets the maximum is 47/5. Multiplication
by any O-unit changes the norm only by a signed power of two and three;
conjugation preserves the norm. This disjointness proves (i).

For (ii), write each source coordinate as (a+b*sqrt(6))/5. The complete
finite coordinate lists obey

```text
source: a+b = 0 mod 5, a-b != 0 mod 5;
target: a-b = 0 mod 5, a+b != 0 mod 5.
```

At the split prime P_+=(5,sqrt(6)-1), every source coordinate is regular,
whereas every target coordinate has a pole. All elements of O are regular
there. Regularity is preserved by arbitrary O-linear combinations and
O-offsets, proving (ii). Equivalently the source and target have opposite
split-prime-five conductor components. This is a full-conductor obstruction,
not merely a norm mismatch. Conjugation exchanges the two components.

The conclusions concern these operations on this rational source. They
leave operations conditioned on an ordinary source open.
