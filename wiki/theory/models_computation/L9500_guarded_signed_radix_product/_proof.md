---
name: theory/models_computation/L9500_guarded_signed_radix_product/_proof
title: "Ordinary block coordinates, complete products and exit gates"
desc: "Source residues, canonical end guards and target carries remain correlated throughout the product."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Ordinary block coordinates, complete products and exit gates

## Exact coordinate

The complete shortcut words 1101110 and 1110110 have maps

    F0(n)=(243n+287)/128,  n=91 mod128;
    F1(n)=(243n+251)/128,  n=39 mod128.

Every boundary of an infinite concatenation is odd. After the first, each
boundary is also 4 modulo9: reduce its block equation modulo9, where both
carries are 8 and 128 is 2. Hence these boundaries are 13 modulo18. The
change of coordinate

    nu=(115n+269)/18,     n=(18nu-269)/115

is a bijection from positive n=13 mod18 to E. Substitution gives
128nu'=243nu-115s, where s=-1 for F0 and s=+1 for F1. The seven-bit guard
first fixes nu modulo64; requiring the endpoint to be odd fixes nu=s
modulo128. Conversely this latter residue, together with nu in E, gives
the indicated whole word and odd endpoint. Checking 115n+269=18nu modulo256
verifies the source residue and endpoint parity together. Thus

    nu=s+128t  implies  G(nu)=s+243t.

The map preserves E because 243=128 modulo115. It strictly increases every
nu in D since G(nu)-nu=115(nu-s)/128>0. An infinite original block orbit
gives an infinite G-orbit after its first boundary; an infinite G-orbit gives
an original block orbit by the inverse coordinate. This proves the infinite
ordinary-input equivalence.

The point nu=1 is a positive fixed point of the unrestricted signed formula,
but corresponds to n=-251/115 and is outside E. It controls the ordinary-input
guard. Arbitrarily long finite words and their 2-adic limits do not supply
an infinite orbit of one ordinary integer.

## Complete product for D to E

Write nu=128u+r. The branches are

| r | Initial carry c | Required u modulo115 |
| ---: | ---: | ---: |
| 1 | 1 | 34 |
| 127 | 242 | 42 |

The target is 243u+c. Read r at width seven in the source. Its high tail u
is positive; neither branch accepts u=0. A state (c,t,last) stores the carry,
the required unread tail residue modulo115, and the last input bit. Initial
last is zero. For input a emit b and update by

    b=(243a+c) mod2;
    c'=(243a+c-b)/2;
    t'=58(t-a) mod115;
    last'=a.

The identities 243a+c=b+2c' and t=a+2t' modulo115 preserve the target and
whole-source residue. The carry stays between zero and242. Terminate exactly
when t=0 and last=1. The consumed tail is then a positive canonical word of
the required residue. Flush the canonical binary expansion of c into the
target. Because the last input was one, 121<=c<=242; this flush is nonempty
and ends in one. Conversely, every positive u in the required residue follows
its unique bit path and terminates this way. This proves both directions,
including the canonical source and target conditions.

Breadth-first closure of the two initial states gives 28061 reachable states,
56122 edges and 122 terminals. The evidence checks every finite transition
and these counts. It also compares literal integers for all 1<=u<20000 in
both branches. The transition identities and canonical end argument, rather
than the finite literal window, prove all-input semantic completeness.

## Complete product for D to D

Require the target's low seven bits to be 1 or127. Set u=u0+128v and enumerate
u0 from zero through127 in each preceding branch. Exactly four cases survive:

    nu=16384v+B,      G(nu)=128(243v+C)+R.

| B | R | C | Required v modulo115 |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 38 |
| 1281 | 127 | 18 | 108 |
| 15103 | 1 | 224 | 65 |
| 16383 | 127 | 242 | 20 |

Read B at width fourteen in the source and R at width seven in the target.
None of these B is 98 modulo115, so v=0 is never accepted. The same product
starts at each (C,t,0) in the table and reads positive v. Its identities and
terminal conditions prove soundness and completeness as above. Its reachable
union has 28062 states, 56124 edges and 122 terminals. The evidence reconstructs
the table from all 256 low-prefix possibilities.

## Finite exit gates

For nu in E let L_k(nu) be the number of legal G sources before the first
exit, truncated at k; it is finite even on an infinite orbit. Write
D_k={nu in E:L_k(nu)=k}. On a legal edge nu to y, either both endpoints
lie in D_k and both depths equal k, or L_k(nu)=L_k(y)+1, by deleting the
first legal source. If nu is outside D_k, so is y. If nu is inside and y
outside, their depths are k and k-1.

For any nonnegative natural g on D_k, therefore,

    H_k(nu)=L_k(nu)+1_(D_k)(nu)g(nu)

strictly drops on every edge except possibly D_k to D_k. On the latter
edges its drop is exactly g(nu)-g(y), proving the reduction. Each fixed D_k
is a regular binary predicate: finitely many composed affine residue guards
determine the first k signs, with the ordinary residue modulo115. The
composition keeps the same whole integer at every intermediate guard.

No finite k or paying g is asserted to settle GE_bin. Relation products
are not descent certificates. The [research interface](../../../research/models_computation/base_six_costs/binary_block_interface.md)
states the remaining readout and cone obligations.
