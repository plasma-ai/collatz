---
name: research/g0_cycles/trace_integrality/cofactor_slices/envelopes
desc: "Nonlinear cofactor envelopes preserve integral entries, while arithmetic splicing escapes a coprime pure-selector obstruction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/envelopes

***

For a positive integer source of multiplier m and forcing b, write

```text
C_j(i)=2^(u_j+E_j(i))*x_(j+i),
E_j(i)=sum_(r<i)e_(j+r),       C_j(K)=2^A*C_j(0),
```

where each u_j is an integer. These are actual dyadic cofactor vectors.
Their normalized forcing `(C_j(i+1)-m*C_j(i))/b` consists of positive
powers of two. Positive sums retain positive normalized forcing. A signed
pair 2^a C_j-C_k does too when a exceeds every difference of their forcing
exponents; positivity of its cofactor follows from the cyclic inverse and
b/D>0. Divide by odd content only if it divides every cofactor coordinate.

Any fixed coordinate order statistic preserves positivity and the endpoint
scaling. It also preserves the sign of the forcing: when b>0 all traces
satisfy C_j(i+1)>m C_j(i), and when b<0 all satisfy the reversed strict
inequality. Applying the same order statistic preserves either inequality.
The entries remain dyadic. Nonlinear selection need not preserve the
[[research/g0_cycles/trace_integrality/cofactor_slices/algebra|source's rational multiplication support]],
so a signed-transport interpretation must test that condition separately.

A positive literal power vector with positive exponent differences gives
integer target states from dyadic cofactor custody and the odd determinant.
The primitive period and maximum then decide rank. Positive cofactor and
positive forcing alone are insufficient: on the five-map source (13,33,83),
the sum (46,232,1164) has forcing (2,4,68), whose last entry is not a power
of two.

## A scoped obstruction for pure phase selectors

Suppose the original source is primitive of odd period K and unit forcing
b=1 or -1. Select at each phase a dyadically scaled original cofactor entry,
then divide by one common odd integer g. If this produces a positive literal
integer target at displayed counts (K,A), every target odd state is an
original source state divided by that same g.

For g=1 a shared state and determinism force the original cycle. For g>1,
the selected original states form a proper subset, since a common divisor
of all source states divides b and is therefore one. The target primitive
period t is consequently less than K. Its repetition count q=K/t divides
both K and A. Therefore no lower target of this pure-selector kind exists
when gcd(K,A)=1, even with common odd-content normalization. At noncoprime
counts the proper-period possibility is not excluded. Arithmetic sums and
differences introduce new values and lie outside this argument.

For positive unit forcing, a minimum envelope has a more precise row law.
If H_i=min_j C_j(i), then

```text
0 < H_(i+1)-m*H_i <= 2^nu_2(H_i).
```

When nu_2(H_(i+1))>nu_2(H_i), the ratio to 2^nu_2(H_i) is a positive
odd integer at most one, so the row is literal. Equal valuations are
impossible, since that ratio would instead be an even integer. The only
other possibility is a valuation drop. Such a drop occurs on two lifted
rows from the one ordinary orbit of 27:

```text
C=(2560,8192)=(512*5,8192*1),
V=(2576,7744)=(16*161,64*121).
```

Their minimum is (2560,7744), with forcing 64 and valuation jump -3.
This is a finite ordinary segment, not a periodic counterexample. A
whole-cycle exclusion of drops is unproved. A minimum with no drops still
has the pure-selector obstruction just established.

## Arithmetic envelopes and their declared finite class

The finite prototype uses raw source traces and traces first normalized to
`M/2<C_j(0)<=M`, where M is the source maximum. For each normalization it
forms single traces, all positive pairs, and positive signed pairs with
`a=1+max_i(E_k(i)-E_j(i))`. It optionally removes common odd content before
normalizing every ray to the same band. For each resulting family it takes
every coordinate order statistic and removes common odd content afterward.
Every literal output is checked through all integer rows and original rank.

The thirteen fixed sources give 3,888 specified order envelopes. The only
distinct descending cycle in this prototype is the five-map control

```text
e=(1,1,5), x=(13,33,83),
C_0=(13,66,332), C_2=(83,416,2112),
(4*C_0+C_2)/5=(27,136,688),
forcing=(1,8,16), word=(3,1,3), states=(27,17,43).
```

Its rank is (3,43), below (3,83). The odd divisor five is cancelled from
the actual cofactor, not assumed absent from individual scalar coefficients.

An adaptive fixed-phase test permits every coordinate value occurring in
these rays and envelopes, follows the exact edge
`P_b(H)=m*H+b*2^nu_2(H)`, and requires H_K=2^A H_0. It checks 1,223 initial
values and finds 82 displayed returns including dyadic copies; its only
distinct descent is the same control. The construction does not exhaust
all source-derived cofactors.

## Period-free splicing and a two-stage repair

To allow a new target density, retain positive odd parts from arithmetic
cofactor entries instead of keeping the source phase lock. For every ordered
pair of source traces use the forcing-alignment shifts
`u=E_k(i)-E_j(i)+d`, d in {-1,0,1}, at every phase i. Form both signs
`2^u C_j +/- C_k`, cancel only whole-vector odd content, and collect the
positive entries' odd parts. This gives actual positive odd integers.

Retain the exact edge `n -> oddpart(m*n+b)` when its numerator is positive
and its successor belongs to the same finite set. A closed component has
an independently checked literal word and its own full closing modulus.
Accept it only if nonfixed and lower in original primitive rank. A return
to the ordinary fixed state would not contradict a least nontrivial source.

On the thirteen sources and the ordinary fixed source, 6,313 arithmetic
traces give 2,711 candidate states, counted by source. This repairs the
minus cycle through 17 to (5,7), its negative ordinary mirror to the
corresponding negative cycle, and the five-map source through 13 to (1,3).
The latter target has determinant seven, while its source has determinant
three; the new admission follows from literal integer rows, not a transfer
of the old determinant congruence.

The pair family misses that target from the five-map source through 17.
A tested two-stage repair is

```text
e=(1,3,3), x=(17,43,27),
C_0=(17,86,432), C_2=(27,136,688),
U=C_2-C_0=(10,50,256),
V=2*C_0-C_2=(7,36,176),
U-V=2*C_2-3*C_0=(3,14,80).
```

The odd parts of U_2 and (U-V)_0 are 1 and 3. They close with word (1,4),
rank (2,3), below (3,43). Intermediate forcing may have either sign; the
final target is checked directly. This is a pointwise arithmetic construction,
not a conjugacy of induced source maps.

**Standing and remaining input.** These constructions and scoped obstructions
are author-recorded. No finite generated set is proved closed under the
ordinary map or forced to contain a nonfixed lower-rank return. The
[[research/g0_cycles/trace_integrality/cofactor_slices/projection|full cyclic projection and residual repair]]
provides a second tested route to new cofactor values, with its own exact
ordinary existence gap. The examples do not establish L526.
