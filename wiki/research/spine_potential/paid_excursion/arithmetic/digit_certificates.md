---
name: research/spine_potential/paid_excursion/arithmetic/digit_certificates
desc: "Complete finite binary carry systems, rational certificates, leading-prefix obstructions and marked numeral collisions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/paid_excursion/arithmetic/digit_certificates

***

The [[theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity/_index|all-width binary theorem]]
has an analytic proof. These finite certificates test its conclusion and
retain the attempted global charge. They are author evidence, with no
independent verification tier and no infinite rank-price conclusion.

## Complete numeral collisions

Let B_(b,k)(t) count every subword of lengths one through k in the full
canonical base-b expansion, including distinct beginning and ending
markers. The following literal A/B edges preserve the indicated complete
profile. They are not tests limited to an initial or final digit window.

| t | z | Branch | Preserved profile |
| --- | --- | --- | --- |
| 55 | 62 | B | B_(2,1) |
| 111 | 125 | B | B_(2,2) |
| 223 | 251 | B | B_(2,3) |
| 32 | 48 | A | B_(3,1) |
| 20616 | 30924 | A | B_(3,2) |
| 879 | 989 | B | B_(2,1) and B_(3,1) |
| 307631 | 346085 | B | B_(2,2) and B_(3,2) |

Every ratio z/t is at most 3/2. Thus an arbitrary correction depending
only on the specified profile cannot add the missing unit of gain to
log_q(t) when q>3/2. The joint two-base width-two witness has unchanged
native original 1230523 and endpoint 1384339. This finite obstruction
does not establish an all-width result for joint bases.

## The full finite constraint system

Fix memory k. A variable w(s,b) assigns the weight of appending b to
s in the binary shift register; e(s) is the terminal weight. For every
register edge s->s' the upper and lower Bellman inequalities impose

    w(s,b) <= a+U(s')-U(s),
    w(s,b) >= V(s')-V(s).

They imply -O(1)<=G(n)<=a bit_length(n)+O(1) on every positive input.
The A transducer compares input 2u, whose initial bit is 0, with output
3u. The B transducer compares input 8u+7, whose initial bits are 111,
with output 9u+8. After these fixed input prefixes, the multiplication
carry starts at 0 for A and 8 for B. Each state includes the carry and
the last k input and output bits. On every transition the constraint is

    output weight-input weight >= H(next)-H(current).

For every reachable canonical terminal state, flush the remaining output
carry and include both terminal weights and every initial input weight.
The terminal inequality requires this total, plus H(final)-H(initial),
to be at least one. The empty u=0 case of B is included. This describes
all positive inputs; no height cutoff replaces admission. The retained
constructor builds the entire integer system from k alone.

## Exact optima of these finite systems

The evidence stores rational primal values and explicit leading-prefix
cycles. It regenerates each integer constraint system, checks every
inequality by rational arithmetic, and replays every prefix arc at its
own positive literal source. The resulting optima are

| Memory k | Minimum a | Prefix-cycle edges | Total bit increase |
| --- | --- | --- | --- |
| 4 | 8 | 8 | 1 |
| 5 | 7 | 7 | 1 |
| 6 | 19/3 | 19 | 3 |

Here is why a prefix cycle supplies a lower bound for every feasible
solution, rather than merely diagnosing the displayed primal. The A
carry graph has a strictly positive stationary flow and zero average
weight defect. Feasibility makes its edge defects coboundaries. For
k=1,...,6 the exact graph equations have rational rank 4*2^k-1.
The checker proves this rank from a modular lower bound at prime 65537
and the matching explicit kernel: constant transition weight, de Bruijn
coboundaries, and an additive constant in the carry potential. The
dimension of this kernel is 2^k+1. Therefore every feasible w has form

    w(s,b)=c+K(s')-K(s).

Its total numeral value is c times bit length plus a function of the
leading k bits and a fixed initial constant. The upper constraint gives
c<=a. Along each actual prefix arc, unit gain implies
c times its bit increase plus the difference of those prefix functions
is at least one. Around a prefix cycle the differences cancel, giving
c>=number of edges/total bit increase. This proves each table's lower
bound; the rational primal meets it.

These are cycles of the feature graph. Each arc has a separate integer
witness; none is asserted to be a cycle of the positive integer map.
The complete constraints and exact witnesses are under
`evidence/assets/binary_certificate_k4.json`,
`evidence/assets/binary_certificate_k5.json`, and
`evidence/assets/binary_certificate_k6.json`.
No floating primal, numerical dual, or optimizer status is evidence.

The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|entry point]] also checks eight literal B families
t=8^r-1 ->9^r-1 through r=128, including the native original
4*8^r-5 and every intervening parity bit. These moving originals enforce
the universal certificate ceiling; they do not give one infinite source.

The general theorem excludes increasing any fixed binary window as a
repair. A joint two-base construction or an ordered unbounded-memory
charge would need a new argument and complete source evaluation. Neither
is established by the finite certificates here.
