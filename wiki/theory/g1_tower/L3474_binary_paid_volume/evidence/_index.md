---
name: theory/g1_tower/L3474_binary_paid_volume/evidence
desc: Exact volume sums, exhaustive paid binary classes through order four and a raw dual/content certificate.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:31:09Z
---

# theory/g1_tower/L3474_binary_paid_volume/evidence

[[theory/g1_tower/L3474_binary_paid_volume/_index|..]]

[[theory/g1_tower/L3474_binary_paid_volume/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3474_binary_paid_volume/evidence/main.py`.

The default entry point checks the six polynomial volume identities for
orders 1 through 100, exact assignment maxima through order five, and the
rational logarithm comparison 2^46>3^29. It exhausts every tail of length
3n at n=1,2,3,4 (4680 tails total), with the earlier 2n bits all one.
Removing s earlier ones scales every W_j by 3^(-2s), leaves the
contact kernel unchanged, and scales 2^E by 2^(-3s). The gain improves
by (9/8)^s, so this worst-prefix price covers all earlier prefixes.
The returned gains are at least 34,94,205,369 bits using 5N/4, without
any coefficient-content credit.

At n=8 the zero, one and popcount tapes have exact squared-Gram means
and dual lower powers 24716,24795,24862. These means also supply the
finite thresholds compared with the projection-ideal lower bounds in L3476.

At n=10 on the all-one tape, an exact Gram inverse certifies every nonzero
raw lattice vector has norm at least 2^38691. The coefficient content of
ten returned independent basis rows contains 1441 to 1443 powers of two;
these must be subtracted from precision when the content is removed. This guards
against confusing primitive polynomial cost with raw lattice length.

No external data is read. Saturated kernels use integer Hermite normal
form. Weighted reduction proposes vectors; every membership, divisibility,
gain and dual inequality is checked by exact arithmetic. --quick reduces
the tail grid to n=1,2 and omits n=8,10; it does not certify the full grid.
Expected runtime is under two minutes on a typical development machine.

All checks are author evidence. The infinite claims are established by
the written arguments; finite grids do not prove their asymptotics.
