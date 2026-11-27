---
name: theory/g2_divergence/L4868_single_odd_move_original_price/_proof
title: "Exact original price and finite occurrence for a single odd-letter move — proof"
desc: "Complete argument, hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Exact original price and finite occurrence for a single odd-letter move — proof

***

Let the actual input prefix be u 1 0^d, with |u|=j and s(u)=p.
Move this one odd letter to obtain u 0^d 1, keeping the endpoint fixed.
The complete source difference, including u, is exactly

    Delta = 2^j (2^d-1)/3^(p+1),       m=n-Delta.             (A)

This follows by multiplying the local carry change 2^d-1 by 2^j and
cancelling the common suffix power of three. The ordinary-source integrality
condition is

    d even and v3(d)>=p.                                   (B)

Indeed v3(2^d-1)=0 for odd d, and is 1+v3(d) for even d.
If (B) holds and 0<Delta<n, the alternate prefix really is the parity prefix
of m: its branch equation fixes the unique residue modulo 2^(j+d+1).
The endpoints agree, so m<n inherits both divergence and H2. No later endpoint
has been substituted for the original price. Choosing d=2*3^p gives a concrete integral family; the retained evidence realizes it for p=0,...,6.

The minimal displacement repair cannot itself supply cofinal edits on a fixed
source. Before this odd step, x+1<=(3/2)^p(n+1), because an odd step multiplies
x+1 by 3/2 and an even step does not increase it. The actual d subsequent
zeros require 2^(d+1)<=3x+1. Hence, with H=log2(n+1),

    2*3^p <= d <= H+(p+1)log2(3/2).                         (C)

For fixed n, only finitely many p satisfy (C). Also positivity m>0 remains a
separate inequality. This is an exact failure point of the single-letter
repair, not an obstruction to multiple-letter edits or arbitrary paid cousins.
In particular, equal length and weight do not prohibit an integral smaller original: T_100(5)=T_001(4)=2.

For fixed n, every successive odd location increases p, and the finite
interval preceding its next odd step has finite length. Thus the displayed
bound permits only finitely many actual occurrences on that source, not
merely finitely many values of p. The case d=0 is the identity and is
excluded by the claimed positive displacement.

## Controls and scope

The branch equation and its unique binary residue use an ordinary integer
source m with 0<m<n. Ordinary positivity and the full prefix factor 2^j/3^p
cannot be dropped. In 3x-1 the carry change reverses sign; the same edit
increases rather than decreases the original. The analogous 5x+1 edit has
denominator 5^(p+1), so its own divisibility conditions must be checked.
Even if satisfied, a conditional common future would not prove convergence.
No arbitrary orbit is asserted to supply a usable edit.
