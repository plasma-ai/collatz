---
name: theory/g0_cycles/L2710_local_u_multiple_target_supplier/_refutation
desc: "Even an occupied full-U strip with normalized minimum above one can require a nonzero remainder in every target carry."
tags: []
sources: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:19:42Z
---

# theory/g0_cycles/L2710_local_u_multiple_target_supplier/_refutation

***

Use

```text
e=(3,1,1,2,1,2,1,3,2, 3,1,3,1,1,1,1,2,1),
(t,a)=(9,15), D=13085, M=52451, f=2617,
min(x)=4199/2617>1,
H=(1,1,1,3,2,2,1,1,0), U=(3,1,1,1,-1,-3,-3,-5,-2).
```

Exact reconstruction verifies every positive ordinary forcing-f phase,
its exact valuation, primitivity, changing H and all integer unit U
coordinates. Complete height enumeration gives 132 legal words. Exactly
16 pass the actual gate D/f=5, independently recovered by enumeration
of all positive nine-letter exponent words of total 15. Every one of
the 16 targets has at least one phase with R_i-fP_i not divisible by
U_i. The test permits integer coefficients at all phases and uses the
unit U_i, not the larger fU_i; it does not impose periodic coefficients.

One target attaining the minimum of one nonzero remainder phase is

```text
q=(0,0,0,0,0,0,0,1,0),
R=(19733,7727,12899,20657,16147,25529,19801,31010,12283,19733),
k=(-18432,-6912,-10368,-15552,-11664,-17496,-13122,-19683,-7054,-10581).
```

Euclidean division by signed U gives eta_7=2 and every other eta_i=0.
The full forcing equation and A_t=-A_0-f hold with this remainder.
Thus permitting nonzero remainders repairs the actual failed operation,
not just its initial seed.

The source has nonordinary unit S and a shorter cycle at its actual
forcing. It is not globally least and does not refute the ordinary unit
least-source implication. The conclusion refuted here is the proposed
target-preserving restriction to local U multiples.

**Verification standing:** author-recorded argument and exact finite checks.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/evidence/_index|retained checker]] uses corpus inputs only;
its successful execution is not independent review.
