---
name: research/models_computation/nonlinear_divisibility_reserves/compatible_domains
desc: "The initial failed edges give exact compatible valuation classes, while terminal state and height remain literal predicates."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T13:00:40Z
---

# research/models_computation/nonlinear_divisibility_reserves/compatible_domains

***

Put b_a(n)=v2(n+a), a in {0,1,10}. Parity gives
b0*b1=b1*b10=0. If n is even, exactly one of b0,b10 equals one;
if n is odd, both are zero. Therefore

```text
b0*b10=b0+b10-1_[n even].
```

This simplifies the distinct-center cross products. It does not eliminate
the squares b_a^2 or H*b_a.

The four literal source/quotient fixtures are:

| Edge | Source (q,H,b0,b1,b10) | Target tuple | Valuation guard |
|---|---|---|---|
| 514 -> 257 | (118,10,1,0,2) | (14,9,0,1,0) | n=2 mod 8 |
| 560 -> 280 | (76,10,4,0,1) | (35,9,3,0,1) | n=16 mod 32 |
| 517 -> 776 | (29,10,0,1,0) | (76,10,3,0,1) | n=5 mod 32 |
| 523 -> 785 | (35,10,0,2,0) | (301,10,0,1,0) | n=3 mod 8 |

Substitution into n/2 or (3n+1)/2 proves the valuation triples throughout
the indicated classes. The displayed q and H are the fixtures' literal
values, not constants on those infinite congruence classes. An exact
joint cell also intersects with the actual terminal and binary-height
predicates and with the unit and halt guards.

[[theory/models_computation/L9900_paired_terminal_state_domain/_index|L9900 gives the complete one-step terminal-state pair relation]]
by canonical ternary long division, with 213810 even pairs and 182305
odd pairs. Its reachable product has 717067 states. These are exact
finite-state counts with canonical integer representatives, not a search
through a finite interval. A pair's presence does not allow arbitrary
independent choices of height or valuations.

For the composed even-to-odd-exit domains,
[[theory/models_computation/L9899_common_trunk_energy_transport/_index|L9899 supplies an exact same-integer profile identity]]:
n=2^(k+1)u-2 and E(n/2)=3^k u-1 share the profile of u-1, with
literal deletions and insertions. The target state resets to 41 for
k>=8, but the insertion profile still depends on the same u and k.
This is the compatible domain for the
[mixed-energy payment gap](joint_energies/_index.md).

## Bounded-valuation ancestors and the halt boundary

For any unit m>1 with m even, b1(m)>=3 or b10(m)>=2, there is a unit
ancestor p>1 of depth at most four with
b(p) in {(1,0,3),(2,0,1),(0,1,0)} and H(p)<=H(m)+3.
The explicit choices are as follows, in order:

- For m=2 use 5->8->4->2. The value 1 is halted and cannot be a predecessor.
- If b1(m)>=3, take p=2m. Its triple is (1,0,3).
- If b10(m)>=2, take p=2m. Its triple is (2,0,1).
- Otherwise m is even and b0(m)>=2. If m=2 mod 3, use
  p=(2m-1)/3 of depth one, except m=5 mod 9, where
  p=(8m-1)/3 has depth three.
- If m=1 mod 3, use p=(4m-1)/3 of depth two, except
  m=7 mod 9, where p=(16m-1)/3 has depth four.

The divisions are integral in the indicated cases. The exceptions remove
the factor of three from p; the initial p is odd and p+1 has valuation
one. The intervening values are successive halvings of a power of two
times m, so all unit and halt guards hold. The largest factor is below
16/3<8, giving the height bound.

For a paying local degree-two template this can bound its realized
high-valuation values through bounded-valuation ancestors. It does **not**
prove coefficientwise elimination of H*b or b^2: that would require
different realized b/H slopes in each claimed terminal-state slice.
Those slice realizers have not been supplied. The exact feature returns
of [[theory/models_computation/L9883_local_feature_circulation/_index|L9883]] already refute the local rank without that missing step.

## General finite local-feature return

The obstruction extends beyond the displayed machine when the reserve
depends only on finite-range q, binary height and finitely many fixed
two-adic-center valuations. Choose a finite parity prefix w whose residue
class contains none of the centers; all its sources then have the same
finite valuations. Such a class exists once the number of length-|w|
classes exceeds the finite number of centers.

Extend w by odd and even letters to a block B+ whose logarithmic
multiplier beta lies strictly between zero and one. This is possible by
the irrationality of log_2(3), choosing sufficiently many odd letters and
then enough even letters. Let B-=B+E, with logarithmic multiplier beta-1.
Greedily choose B+ or B- to keep cumulative endpoint logarithmic
multipliers in [0,1). Every block begins with w; append w after the last
measured endpoint as well.

For any desired finite number of blocks, one residue modulo the full
parity precision realizes the concatenation. Choose an arbitrarily large
positive representative in a unit residue modulo three. All internal
iterates then exceed one, and all affine corrections are negligible
relative to the source. Endpoint binary heights occupy a fixed finite
window independent of the number of blocks. More endpoints than the
product of that window's size and the range size of q force a repeated
complete local feature. Strict descent along the intervening literal
orbit is impossible. No assertion about a growing feature window or
additional three-adic centers is made.
