---
name: theory/g0_cycles/L10204_fixed_denominator_two_flip_ray/_proof
desc: "Argument, exact inputs and scope for L10204."
tags: []
sources: []
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:30:00Z
---

# theory/g0_cycles/L10204_fixed_denominator_two_flip_ray/_proof

***

## Exact ray and its ordinary inverse

Use $H=40$, $B=2^{40}$, $C=B+1$, $c=B-1$,
$\delta=C$, $d=c/3$, and $\Delta=(B^2-1)/3$.
The base oriented pairs, at phases $i=0,1,2$, are

    (6695370645443280859781023063256421717,5910304007004853743007971),
    (8865456010507280614511957,8307421187651),
    (12461131781477,11).

Direct substitution gives normalized word $(41,41)$ with both columns
flagged, literal exponent pairs $(81,1)$ with exchanged orientation,
and reduced sum and difference denominators $(C,c/3)$ at every phase.
These are the H40 base pairs of L2378; their six ordinary values and
exact valuations are also checked directly by the present evidence.

Let $S_i,W_i$ be their sums and differences. Put

$$L=C\,3^7\,2^{125}
=102281730587058934519623690885265650880907442722439168.$$

For every integer $u\ge0$ set

$$S_i(u)=S_i+uL3^i/2^{41i},\qquad W_i(u)=W_i.$$

All three sum increments are divisible by $4B$ and by $C$.
The inverse formulas therefore give positive odd ordinary pairs;
the increments of both inverse entries are even integers. The two sum
recurrences and both signed difference recurrences are unchanged, so
the exact literal exponent pairs persist. Since $S_i$ changes by a
multiple of $C$, its gcd with $C$ is unchanged. The differences are
fixed, so their reduced denominator is unchanged as well.

By L10203 the particle increments are

$$P_i(u)-P_i=Q_i(u)-Q_i
=u\Delta\,3^{7+i}\,2^{124-41i}.$$

At the incoming phases $i=0,1$ their binary valuations exceed 82,
so both $v_2(3Q_i(u)+\Delta)$ remain exactly 82. At the post-flip
phases $i=1,2$ the binary increment valuations exceed 41 and their
ternary valuations exceed the base valuations 6 and 1. Hence the two
post-flip pairs $(v_2(P),v_3(Q))$ remain $(41,6)$ and $(41,1)$.
Every particle is positive. Since $P_i-Q_i$ is fixed and both grow
linearly, $Q_i/P_i$ tends to 1. Every prescribed fixed ratio band
around 1 therefore eventually contains all three phases. The exact
samples also satisfy $P_i/2<Q_i<2P_i$.

Finally

$$
0<\sum_{i=0}^1\log(1+\Delta/(3Q_i(u)))
<\sum_{i=0}^1\frac{\Delta}{3Q_i(u)}\longrightarrow0.
$$

This proves the infinite-family conclusion. At $u=0,1,2,1024,2^{40}$,
the last rational upper bounds are approximately
$4.013\cdot10^{-14}$, $5.254\cdot10^{-30}$,
$2.627\cdot10^{-30}$, $5.131\cdot10^{-33}$ and
$4.778\cdot10^{-42}$; the replay uses exact fractions.

## What this refutes

Fixed actual height denominators, unit forcing, two high events, fixed
valuation tags and a finite positive particle band do not yield a
uniform positive local harmonic mass, or a bounded particle scale.
The family has two flips and no odd-twist closing seam. It does not
assert crossing-seed reachability. Its arbitrary fixed band is not a
claimed full-source $D/M$. Thus it refutes the stated local substitutes,
not a complete-source concentration theorem, primitive-sum cancellation,
or E_min. A full-source inequality must consume additional closure
information. The native changed-map controls remain outside any asserted
exclusion.
