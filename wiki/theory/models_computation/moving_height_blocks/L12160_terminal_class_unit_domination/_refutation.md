---
name: theory/models_computation/moving_height_blocks/L12160_terminal_class_unit_domination/_refutation
desc: |
  Exact argument and scoped mathematical limitations.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T05:45:00Z
---

# theory/models_computation/moving_height_blocks/L12160_terminal_class_unit_domination/_refutation

***

Let B be the accelerated odd 3x+1 block ending at the first valuation
sum above its starting binary height, with 1 absorbing.

The proposed comparison is unit native/reference domination separately in each fixed terminal class.
This is stronger than the existing global allowance, and is false.

Fix h,k,prefix 1 and a terminal segment of length ell=ceil(3(h-1)/8)
with d odd bits. Its native population has N=binom(h-1-ell,k-1-d)
sources. Its h-step endpoint z satisfies the terminal congruence modulo
3^d. The trial reference averages uniformly over the exactly 3^(k-d)
members of that congruence in [3^k,2*3^k), with total mass N. In both
native and reference sums use the same rational original-source proxy
2^h*z/3^k, retaining it at both boundaries, and the homogeneous two-block
weight defined below. The terminal segment is written in time order.

| h,k | terminal segment | N | native proxy survivors | certified Q/R lower bound |
|---|---|---|---|---|
| 8,5 | 010 | 4 | {335} | >5.7372450006 |
| 10,7 | 1000 | 1 | {1407} | >12.8125528180 |
| 12,9 | 10100 | 1 | {6911} | >4.9084902607 |

Every sign is certified by integer square-root enclosures at scale 2^64,
not by the floating discovery comparison. These finite examples refute
the claim of unit domination uniformly over all heights for this specified
conditional reference.
They are below 71, and do not refute an h>=71 theorem, the original HIGH,
OH, the original residue-reference allowance, or a sum with compensation
between classes.

There is a second accounting point: the sum of these terminal-conditioned
references is not asserted to equal the old uniform residue reference.
The terminal congruence inventories can overlap across different terminal
words. A future proof using this new reference must also pay its difference
from the original reference; L11478 cannot be imported automatically. To
avoid that extra obligation, use the local transfer to rewrite the native
continuation while keeping the original reference exactly as it stands.

A possible repair remains a signed sum over the actual original
population, with carry membership retained and positive parts taken only
at the allowed aggregate level. The transfer removes approximation
error in a conditioned continuation value. It does not bound the resulting
signed aggregate, and the counterexamples prevent assigning a local unit
budget to each terminal class.

For completeness, the homogeneous two-block weight is g_2=sqrt(3^T/2^A).
Starting at the candidate z, first strip the raw tail: if z is odd apply
3z+1, then remove all powers of two; if z is even remove its powers of two.
The first counts are the specified k plus that extra odd edge, and h plus
the removed valuation. Add the actual odd count and valuation of the next
moving-height block. Freeze at 1. Both endpoints must remain at least
the same x_ref=2^h*z/3^k.

The h=10 certificate uses N=1 and 729 reference candidates. At scale
2^64 the native sum has lower integer bound 88644351465533472768, while
the unnormalized reference sum has upper integer bound
5043626600897055544019. Since the former times 729 is strictly larger
than the latter, the asserted unit comparison is false. The checker
enumerates all 512 native sources and all 729 reference candidates for
that class, checking the original proxy guards at both boundaries.


**Verification record.** Complete author argument with exact finite replay, without independent review. All unproved population comparisons remain explicitly open.
