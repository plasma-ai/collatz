---
name: theory/models_computation/L9501_gated_reader_cone_obstructions/_proof
title: "Positive duals and lexicographic zero-drop restriction"
desc: "Weighted literal edges separate five feature cones and force every coordinate of a proposed finite tuple to tie."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Positive duals and lexicographic zero-drop restriction

Use [[theory/models_computation/L9500_guarded_signed_radix_product/_index|L9500's ordinary domain E, partial map G and exit sets D_k]].
All words below are canonical binary words. The two orientations are least
significant bit first and most significant bit first. A feature belonging to
one context is zero in every other context; coefficients are independent
between contexts.

## Feature definitions

For D=D_1 the contexts are s(nu)=+1,-1. Consume seven low bits and read the
positive tail u=nu>>7. The register bank initializes x=1,y=0 and uses

    x'=a*x+b*y+e,      y'=c*x+d*y+f,

with a,b,c,d,e,f in {0,1}, a+b<=1 and c+d<=1. There are 36 allowed maps per
digit and 1296 ordered pairs for the two digits. Retain both final register
outputs from every pair, the bit length of u, a constant one, v2(nu-s(nu)),
and floor(v2(nu-s(nu))/7). There are 2596 features per context, 5192 total.
Every register is between zero and one plus the number of consumed bits.
This does not classify all linearly growing matrix systems.

For the pattern bank choose maximum length m. For every binary word w of
length one through m, each orientation and d in {0,1,2}, retain

    Q_(w,d)(u)=sum (j+1)^d

over occurrences of w starting at zero-based position j in that orientation.
Add the same constant and two valuation features. After duplicating contexts,
there are 174 columns for m=3 and 750 for m=5. The functions are defined by
finite exact counts. Pattern matching and binomial counters also realize
these counts as nonnegative weighted readouts.

The combined cone uses both the 5192 register columns and the 750 pattern
columns. Its 5942-column presentation keeps harmless duplicate columns.

The lookahead bank uses D_2, four contexts (s(nu),s(G(nu))) and the tail
u=nu>>14. L9500's four low prefixes show this tail is positive. Use patterns
through length five, both orientations, all three degrees, and the same
constant and valuation features. There are 1500 columns. Its payment domain
is D_2 to D_2, so the complete context guard includes the third sign of the
same ordinary source orbit.

## Exact finite obstructions

Each retained file gives weights mu_i>0 summing to one and literal edges
nu_i to G(nu_i) with, for every feature f_j of its bank,

    sum_i mu_i (f_j(nu_i)-f_j(G(nu_i))) <= 0.

| Cone | Columns | Edges | Exact input |
| --- | ---: | ---: | --- |
| Registers | 5192 | 59 | `evidence/assets/linear_registers.json` |
| Patterns through length three | 174 | 34 | `evidence/assets/patterns3.json` |
| Patterns through length five | 750 | 110 | `evidence/assets/patterns5.json` |
| Register/pattern union | 5942 | 130 | `evidence/assets/combined.json` |
| Two-block lookahead patterns | 1500 | 153 | `evidence/assets/lookahead2.json` |

The evidence clears denominators and recomputes every column using unbounded
integers. It verifies whole-source contexts and each original seven-step
shortcut word. The largest weighted residual is zero in each certificate.
Every target exceeds its source; these are not ordinary G cycles.

Any nonnegative real combination of the bank has weighted total drop at most
zero. It cannot strictly drop on every retained edge. The union has its own
certificate: two separate exclusions would not rule out compensation between
the banks.

## Finite lexicographic tuples

Suppose a finite tuple (h_1,...,h_r) from one tested cone strictly descends
on every retained edge. The first coordinate has nonnegative drop on each
edge, and weighted total drop at most zero by the dual. Its total is therefore
zero. Positivity of every mu_i forces that coordinate to tie on every edge.
On these ties the same reasoning applies to the second coordinate, and
inductively to all coordinates. The whole tuple ties everywhere, a
contradiction. This works even for real coordinates, hence also natural ones.
The leading L_k gate is constant on the tested edges.

Other feature banks, nonlinear combinations, regular partitions, register
coefficients or dimensions, and arbitrary paired relations are not excluded.
In particular the 16392-column coefficient-one branching bank remains
undecided; its finite instances are continuation inputs, not further duals.
