---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/central_countercontrol
desc: An ordered small positive auxiliary forcing gives an exact nonprimitive central clearing for the prefix and cyclic-interval functionals.
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:35:00Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/central_countercontrol

***

## 5. A proposed order-based central exclusion is false

It is tempting to exclude a positive auxiliary h with A*h an integral
nonnegative vector, h in exactly the unit source's order, and max h<1/3.
The following exact witness refutes that proposed lemma:

    word = (1,1,1,4,2), q=269,
    z = (323,619,1063,1729,341), y=z/269,
    v = (24,36,54,81,32), h=v/269,
    A z = 269*1, A v = 269*(0,0,0,1,0).

All y>1. Both vectors have order (0,4,1,2,3), and 3*81<269.
The witness retains the connected matrix and both incidences. The
failed lemma's missing input is the exact profile/forcing coupling;
replacing that coupling by order and a nonnegative integer residual
is false, not just unproved.

It also yields an exact central countercontrol for the *new* functional.
For any sufficiently large M divisible by 12 with M=65 modulo 269,
put d=M/12 and

    k=(1+120M)/269, c=269k=1+120M,
    Y=k z, H=(z+M v)/269.

These are integer odd Y and H. The joint content of (c,Y) is k.
The common profile has the correct order and

    A H = 1 + M*(0,0,0,1,0),
    Y-H = M*(120z-v)/269,
    R=(81M-1230)/538 < M/6 = 2d.

The displayed tail is positive and strictly increasing in rank, so
the full original rank-floor conditions survive and the tail is nonzero.
For example M=3024, d=252, k=1349, c=362881 gives
H=(271,407,611,917,361). There is a dyadic example too:
`12*2^239 = 65 modulo 269`, so d=2^239 works exactly. Both have
min Y>c. Neither has primitive content. Dividing by c recovers the
unit rational source; H then lies above that small source, so these
examples do not refute positivity propagation with unit rank floors.



The central relation for all cyclic intervals is the same total-residue
budget, so this witness is also central for that stronger functional.
The counterexample refutes only the order-based auxiliary lemma and
central exclusion without primitive or literal-unit input. The
[[theory/g0_cycles/L2608_central_unit_localization/_index|unit localization]]
instead requires a negative residual row. Here all residual rows are
nonnegative. The exact witnesses and their unit normalizations are checked
by the [evidence entry point](evidence/main.py).
