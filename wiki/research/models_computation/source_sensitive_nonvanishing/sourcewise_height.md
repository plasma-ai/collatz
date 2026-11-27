---
name: research/models_computation/source_sensitive_nonvanishing/sourcewise_height
title: "Sourcewise height and native GE exclusion"
desc: "The per-root full-price estimate is equivalent to native GE exclusion; the absolute rate and all other consumers remain separate open statements."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T09:18:19Z
---

# Sourcewise height and native GE exclusion

***

[[theory/models_computation/L10916_sourcewise_compressed_native_height/_index|L10916 states the open estimate]].

The sourcewise target uses exactly the primitive endpoints and logarithmic
bins in [height compression](height_compression.md). It is open. This page
records elementary logical implications at author standing, not an estimate.
Let RC mean exclusion of every infinite positive ordinary native GE history.
Let C denote the Collatz conjecture.

```text
CSU-root: for each positive complete native root s, there is a finite
    constant C_s>=1 such that every switched valid prefix from this same
    root satisfies M<=C_s16^nH^2P^(3/2).
```

No fixed growth rate in s, no constant independent of s, and no free
endpoint are part of this statement. It remains uniform over the entire
term count of that one source. A bound only at a cofinal sequence of
prefixes would also suffice for the contradiction, but the frozen version
above asks for all valid prefixes.

**C => CSU-root, proved as a logical implication.** C forces every native
GE chain from s to terminate, since an infinite native chain would give
an expanding positive Collatz orbit. There are then finitely many valid
prefixes. For example, C_s=1+max M over the switched prefixes (or1 if
there are none) pays the displayed estimate, since every other factor on
the right is at least1. This finite maximum is a proof of implication,
not an arithmetic height estimate adopted while C is open.

**CSU-root => RC, proved conditionally.** The existing CSU-log calculation
is pointwise in the constant. For a fixed root it gives

    R_*(t_B)>=-5300-50ceil(log2 C_s)

on all switched prefixes. An unswitched infinite word is already excluded
by q^B | (115s-d). If an infinite chain switches, every subsequent prefix
is switched and its clock drops by at least2 forever, contradicting the
fixed per-root floor. Every positive starting t has a unique finite inverse
root, so the conclusion covers the physical native domain. Conversely RC
makes the same finite-maximum argument apply at each root. Hence CSU-root
is equivalent to RC and is implied by C. It is not a strictly weaker keystone.

The construction still exposes changing dimension, coefficient forms and
full endpoint prices, which is where a source-sensitive estimate would
operate. The equivalence alone supplies no new estimate. No promise of a
closed-form growth rate for C_s is silently reintroduced.

**First test.** The two frozen roots and one unchanged256-letter Thue root
were tested at all3,18,256 available prefixes, respectively. Their1,14,255
switched grouped systems pass the stronger numerical choice C_s=1,
including all original and coefficient prices (16849 exact checks).
This is finite calibration, not proof of a bound for one infinite source.


The stronger absolute CSU-log estimate and its common clock floor remain
separate open statements. No implication from C to that absolute rate is
proved here. The elementary finite-maximum implication does not make
CSU-root available as a premise while RC is open.

The required arithmetic input remains a bound across the changing native
systems of one root, preserving the complete signed identity

```text
p^B(115s-d_0)-q^B(115t_B-d_(B-1))
  = sum_switch (d_i-d_(i-1))q^i p^(B-i), p=243,q=128.
```

For switched histories the exact content is q^f p^l. The entire endpoint
parts U_*,V_* and the exact coefficient height H remain charged. The
logarithmic bins reduce the dimension cutoff but do not bound exceptional
heights across changing forms and weights. [Transport prices](transport_prices.md)
show why a three-term aggregation does not supply the missing gain.
[Repetition prices](repetition_prices.md) refute an unconditional finite
collision-rate supplier; [shadow repairs](shadow_repairs.md) retain the
scope of the tested real-window alternatives.

All three applications retain separate residuals. RC supplies no exclusion here of the 9/8 or 2187/2048 languages or
every other orbit class needed by L528.
The L527 extension needs the actual reset identity, all i unit terms and
the entire quadratic-height odd 3-free endpoint; even a special-tape
estimate leaves arbitrary H1 tapes, cofinal selection, mixed phase,
fixed-original stabilization and the paid consumer. For C, a primitive
(a,b) at the unchanged positive original n must have an+b nonzero,
v2(an+b)>=K and |an+b|<2^K after every cost. Universal generation and
occurrence of such a form are missing. Native re-entry/donor and
common-endpoint population interfaces remain open as well. See
[applications](applications.md), [reset compression](reset_compression.md),
[native re-entry](native_reentry.md) and [common endpoints](common_endpoints.md).

Recognized published implications are directional. CSU-root <=> RC implies
termination of the native approximate-multiplication instance
(p,q,S)=(243,128,{18,87}) in u=t-1 coordinates, an instance of the
question in Dubickas--Mossinghoff, Math. Comp. 78 (2009), section 1,
map (1.1), pp. 1837--1838,
[journal source](https://doi.org/10.1090/S0025-5718-09-02211-X).
No implication to that whole family, its 4/3 instance or Mahler's 3/2
problem is proved. The rational Periodicity Conjecture of Bernstein--Lagarias
implies RC; the reverse is not proved
([author text, page 3](https://websites.umich.edu/~lagarias/doc/bernstein.pdf)).
No recognized published open problem is known to follow from the local
transport or shadow obstructions alone. No conjecture above is used as a
proved premise.

The sourcewise finite calibration is reproducible with the evidence entry
point's `--part sourcewise_height`. Its inputs are the two frozen physical
roots and a deterministic 256-letter Thue root; all 277 prefixes and 270
switched systems are checked. These different finite roots are not one
infinite source, and passing C_s=1 establishes no asymptotic constant.

The [coupled-price analysis](coupled_prices.md) retains L10919's exact
prefix bounds and L10920's separated periodic comparisons. Neither supplies
a uniform source-conditioned upper estimate. The full common-past gain
is spent by the original-coordinate primitive content in the tested family.
