---
name: research/minimum_source_descent/ordinary_heads/finite_tests
desc: "Exact finite scopes, first-event deficit and conditional grouped repairs."
tags: []
sources: []
created: 2026-10-29T22:33:34Z
updated: 2026-10-29T22:33:34Z
---

# research/minimum_source_descent/ordinary_heads/finite_tests

***

## Complete finite head tests

The test in `evidence/util/early_heads.py` is complete for strict
word-determined heads at its declared finite anchors. For a target with
original threshold X and source odd count J, a head with j<=J odds is
admitted from the source word alone. Its strict price requires 3^j/2^s>X,
which bounds s. Removing initial even source steps from a donor only
improves its price, so it suffices to count heads whose first bit is odd.
There is no arbitrary length, offset or denominator cap in this test.
The eight declared prefixes all completed. AAABBBA, its extension by seven
A blocks, AAABBBABBB and the tested long-B entrance have no such strict
head into own or F at the tested endpoint. This says nothing about heads
with more than J odds, other companions, or a later endpoint.



## Finite cut-energy lower bounds

`evidence/util/cut_counts.py` counts every cut head of each length s<=t+R exactly.
Its contribution is 4^(t-s), with no native-coordinate sampling. The
recurrence uses target residue modulo 3^J, an inverse-even edge r->2r,
and an inverse-odd edge r->(2r-1)/3 when r=2 modulo3. At J=1 the answer
is the parity condition on the preceding even run. It passes 654 direct
word-enumeration comparisons through length eight. These are finite lower
bounds on G, never upper bounds for the omitted lengths.

At 16 blocks with R=8, all four structured and twelve seeded random
AAA-prefixed words completed. None had a strict cut head or an equal-clock
smaller-source tie. The energy lower bounds range from 44085/32768 to
89855/65536. The AAABBBA/A-tail value is 89539/65536. An exploratory extension through 20 blocks is incomplete. Its capped
counts supply no completed census or tail estimate. Only the completed
16-block scope is retained as an exact diagnostic.



## First-event deficit

Let E_t be the event that the first paid own/F certificate is found at
time t, including all heads through the forced-odd cut. These events
are disjoint. Therefore sum_t mu(E_t)<=1 is automatic. To prove a
positive residual one needs a certified strict deficit

    sum_t mu(E_t) < 1,

with a bound for the infinite tail, or its conditional version inside
a specified surviving cell. Summability alone is insufficient: the
disjoint masses 2^-t, t>=1, are summable and exhaust probability one.
Conversely, divergence of upper bounds does not prove divergence of the
event masses; 1/t may bound the masses 2^-t. It invalidates that upper
estimate as a summability argument, not every clipped construction.

[[theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance/_index|The switched-reservoir cylinder family]] still costs exactly 2^-23 after clipping,
with tail 2^(-K-21), as held. The remaining first-event deficit is
unknown. Even proving it would establish product-residual positivity,
not incidence or exclusion of an ordinary minimum. Thus the probability
route has no completed arrow to E_min9.
[[theory/models_computation/minimum_heads/L12182_ordinary_inverse_cut_energy/_index|The deterministic energy bound]]
supplies a different ordinary-source necessary condition, with its own
precise missing lower bound.

## Grouping repairs and their exact scope

The requirement d_i->infinity at every canonical internal gap is real.
For any fixed R starting0 with O(R)>0, the rational collapse

    c_R=2^O(R)(2^E(R)-1)/D(R),
    b=c_R(n+1)-1

has c_R<1 and sends 1^d R to 1^(d+O(R)) 0^E(R), with equal complete
clocks. The leading-zero minimum-deposit inequality
D(R)>=3^O+2^(O+E)-2^(O+1) gives
D(R)-2^O(2^E-1)>=3^O-2^O>0, hence strict contraction;
coefficient comparison proves the identity. The actual denominator of
c_R must divide n+1, and the initial donor must be integral and positive.

For the mixed words with a FIXED internal run of nine ones, the exact
prices and native denominators are

| Grouped R | Price | Native denominator |
| --- | --- | --- |
| 010 1^9 0110110 | 507904/12049093 | 12049093 |
| 01110110 1^9 01011110 | 33030144/2554324075 | 2554324075 |

The outputs are 0^5 and 0^6, and the outer odd runs gain 14 and 19 letters.
Both pass eight complete ordinary-stretch replays with growing outer
depths and with 3 not dividing n+1. Thus fixed-depth grouped classes
survive, even though both original alphabet letters recur. They are
outside [[theory/models_computation/minimum_heads/L12183_bounded_merge_mixed_scale_obstruction/_index|the bounded-merge obstruction]] because the internal run stays nine. They are further
conditional H1 classes, not DOMAIN or proof that the required native
divisor occurs at the actual minimum.

An unbounded-merge escape was tested separately. On alternating versions
of each alphabet with d_i=8+i, enumerate first group sizes k<=24 and
second sizes k<l<=24, all reduced prime-to-six q<=97, every p<4q,
all contracting admitted initial e>=0,a<=2 states, and the exact decoder
without an output-length cap. Both outputs must fit their actual next
odd runs. The A7 tape has 6,240 entry tests, six one-group heads (all
the known single-010 collapse), and 138 admitted second-group tests;
none continues. The A5 tape has 5,264 entry tests and no first head.
The nested K=16 test agrees. This is a finite rejection of the proposed
small-denominator escape, not a theorem about unbounded group sizes or
larger denominators. The fixed-depth positive controls show why large
native denominators cannot be silently discarded.

## Reproduction and standing

The complete finite checks run through `evidence/main.py`. Exact finite
words, counts, heads and scale graphs are retained under `evidence/assets/`;
the reported success is always recomputed. The new grouped examples are
replayed on eight actual finite ordinary histories with growing outer
depths. This does not assert an infinite ordinary realization.
All results have author standing. The all-order arguments, guards and
limitations are on the linked claim pages.
