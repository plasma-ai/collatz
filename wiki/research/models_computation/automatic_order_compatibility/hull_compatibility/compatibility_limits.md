---
name: research/models_computation/automatic_order_compatibility/hull_compatibility/compatibility_limits
title: "Exact limits of residue and scalar renewal payments"
desc: "Maximality precision, mixed-depth cylinders, literal control words and finite exit repairs distinguish the missing renewal inputs."
tags: []
sources: []
created: "2026-10-28T09:30:00Z"
updated: "2026-10-28T09:30:00Z"
---

# Exact limits of residue and scalar renewal payments

***

## Maximal blocks and their bits

For Z=17A+65 the identities are exactly

    g: Z -> 81Z/64,   h: Z -> (Z+65)/2.

At an odd enabled top put r=floor(v2(Z)/6). If v2(Z)-6r is in
1,...,5, the g-run ends at a raw exit. If the remainder is zero, the
next top is even and its maximal h-run has length s=v2(g^r(A)).
The equation 6r=v2(Z) applies to this latter case, not to every finite
g-run. A raw exit with v2(Z)<6 has no g move.

A *literal* word g^r h^s consumes 6r+s divisibility bits. Requiring it
to be a complete maximal phase additionally requires its endpoint odd,
which is one more bit. For example 15 follows ghh to 5, but 271=15+256
follows ghh to 86 and needs another halving. The modulo-256 cylinder
does not specify maximal s=2. This is the same reserved-boundary issue
already retained in L7735.

## Survivor counts

The six-bit-lookahead cylinder enumerator returns 109645 rows at nominal depth 36; these are mixed-depth cylinders
with lookahead, not 109645 classes modulo 2^36. Removing the extra
high-bit lifts leaves 13917 distinct words crossing that bit depth:

| Consumed clock | 36 | 37 | 38 | 39 | 40 | 41 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Distinct words | 3970 | 1133 | 1455 | 1869 | 2402 | 3088 |

Of the original rows, 13917 are canonical sources for those words and
95728 are higher lifts. The numbers of words ending exactly at clocks
12,18,24,30,36 are 9,43,196,882,3970, respectively. They satisfy
f_m=f_(m-1)+f_(m-6), f_0=1. None of these counts excludes a specified
positive integer. The entropy intuition is not a renewal certificate.

## What the failed potentials actually show

For the length-plus-valuation readout, the endpoint term does not vanish:

    Delta Phi = Delta length + w( v2(Z_end)-v2(Z_start) ).

On the J source 30593743, the bit length rises by one while the
valuation drops by twenty. Weight w=1 therefore pays that block.
Consequently a weight-independent telescoping claim across this block is false.

The all-edge linear potential is nevertheless refuted correctly. For
Phi(A)=length(A)+w v2(17A+65), or log2(A)+w v2(17A+65):

- w<=0 fails at 15->g20, where the valuation drops from 6 to 0 and
  the numerical length increases;
- w>0 fails on an incoming halving 2A_k->A_k, where A_k is the
  positive solution of 17A_k+65=0 mod2^(6k). The old valuation is
  zero, the new valuation is at least 6k, and the length drops by one.

Taking k large proves the exclusion for every real w. It does not
exclude arbitrary source-dependent readouts.

For the landing-length readout, set psi(A)=bit_length(g^r(A)), with
r=floor(v2(17A+65)/6), including r=0 at even tops. The incoming
halving 61187486->30593743 has key 26->27, so it is unpaid. This is
not a proof against every function of block letter and length. The
centre-growth inequality supplies growth information, not a well-founded
rank. L7600/L7601 and the retained scalar obstructions
must retain their exact hypotheses.

The further assertion that every infinite noncyclic path needs infinitely
many *expanding* maximal blocks is not proved by this block calculation. An eventual
bound r<=2 would force numerical descent, so an infinite path must have
infinitely many r>=3. Contracting blocks with larger r and centres are
not disposed of by that observation. For a noncyclic infinite integer
path the g-source values tend to infinity, and the exact product gives
H <= (4 log2(3)-6)G+o(G); this necessary condition supplies no payment.

## Literal control contexts and their repairs

The signed cycles give the following whole words and target counterparts:

| Control source | Word | Signed affine map | 3x+1 affine map | Target centre |
| --- | --- | --- | --- | --- |
| 5 | 110 | (9x-5)/8 | (9x+5)/8 | -5 |
| 17 | 11110111000 | (2187x-2363)/2048 | (2187x+2363)/2048 | -17 |

All rotations were rebuilt, with their actual guards. For the first
word the positive guard is x=3 mod8; the signed guard is x=5 mod8.
No target parity word is silently reused at a control source. One
literal whole-cycle word suffices to contain a signed control loop;
there is no need to assert a minimum over an unspecified notion of context.

The quinary cycles are different. Their words 1110000 and 1100100
give (125x+39)/128 and (125x+51)/128, with centres 13 and 17.
The ternary counterparts have multipliers 27/128 and centres 19/101
and 31/101. Both quinary cycles are contracting positive-offset words.
Thus 'all expanding positive-offset words have negative centres' is
shared by 3x+1 and 5x+1 and is insufficient to exclude either cycle.

Construct f(x)=(9x+5)/8 on x=3 mod8 and retain every even halving.
Its maximal f-run has r=floor(v2(x+5)/3). The L7732 checkpoint
construction, now using f, is a natural-pair partial comparison. It
pays every halving and every phase ending at a raw exit or below its
source. In particular r<=5 pays: if s>=1 and x+5=8^r u, then

    x - f^r(x)/2 >= ((2*8^r-9^r)u-5)/2 > 0.

For 1<=r<=5 the positive coefficient is at least seven. If s=0 the
phase is a raw exit instead. This is a quantitative ternary feature;
the analogous one-phase quinary inequality already fails.

The finite test paid 49999 halvings and 12500 f edges below 100000.
It is not globally complete. Put K=f^6h. The exact source

    x=836892360699

executes K^2 to 859884026861, a raw exit. The first comparison has
ranks (0,0) and (848310304763,6), so it fails. The two-phase raw-exit
basin repairs it, with clocks 15,14,13 at 2x,x,f(x). All 14 edges
and incoming powers 2^s, 1<=s<=20, replay correctly. The same script
constructs and replays a K^3 source for which the two-phase repair
again fails on its first f edge. This is a fixed-depth obstruction,
not a reason to discard compression or the full comparison frame.

**Post-mortem.** The exact positive/sign change is useful for a repeated
word, and the quantitative multiplier buys local numerical payment.
Neither is the all-context gluing input. Repairing one outgoing checkpoint
must propagate its real exit clock through incoming halvings, as the
successful finite patch does. Arbitrary renewal remains unknown.


## Canonical prefixes and remaining scope

[[theory/models_computation/L7745_canonical_affine_endpoints/_index|The canonical endpoint proof]] gives both the rectangle and
the lifted unpaid endpoint, while [[theory/models_computation/L7746_length_valuation_obstruction/_index|the all-weight scalar obstruction]]
states the exact class ruled out by the cancellation examples.
[[theory/models_computation/L7747_guarded_cycle_lower_bound/_index|The finite cycle bound]] records its finite computational scope.
None supplies a global renewal payment. The successful source-finite repair
is [[theory/models_computation/L7743_thue_morse_hull_parser/_index|the full factor-hull parser]], whose finite iterations still
have [[theory/models_computation/L7744_iterated_hull_basins/_index|a precise all-depth coverage failure]].
