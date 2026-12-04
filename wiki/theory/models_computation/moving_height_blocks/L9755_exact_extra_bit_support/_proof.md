---
name: theory/models_computation/moving_height_blocks/L9755_exact_extra_bit_support/_proof
desc: |
  Proof of L9755, with its precise native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# theory/models_computation/moving_height_blocks/L9755_exact_extra_bit_support/_proof

***

Expanding C_(i+1)=3C_i+2^A_i with A_i=i+E_i proves the sum in the
statement. Weak compositions of b into t parts number binom(t+b-1,b).
The full carry parser determines the first t-1 valuations uniquely; the
fixed total t+b then determines the last. Thus their carries are distinct.
This is support for words, not by itself a native source guard.

At b=1 put the extra bit at position i and sum the two geometric pieces
to obtain

\[
c_i=3^t+2^i3^{t-i}-2^{t+1}.
\]

The consecutive difference is 2^i3^(t-i-1)>0. Binary search therefore
tests membership in O(log t) comparisons of exact integer powers; this
counts comparisons, not unit-cost arithmetic on arbitrarily large powers.

For a block of source height h, t<=h+1 and a=t+1>h. The last inequality
also holds for absorption: 2^a=3^t x+C>x if the endpoint is 1.
Hence t is h or h+1. If t=h, total valuation a=h+1 and every proper
prefix has sum at most h. An odd endpoint is equivalent to

\[
3^h x+c_i\equiv2^{h+1}\pmod{2^{h+2}},
\quad\hbox{or}\quad
x+1\equiv-2^i3^{-i}\pmod{2^{h+2}}.
\]

This congruence forces all prescribed valuations exactly: reverse the
positive odd endpoint through the word, or use its unique parity residue
modulo 2^(a+1). Retaining the representative x in the source binade
therefore gives exactly the native sources of case (i).

If t=h+1, a proper prefix must not exceed h, so the extra bit is last.
The first h valuations are 1, which forces x=-1 modulo 2^(h+1).
The only original of that height is x=2^(h+1)-1. Its endpoint before
that last edge is 2*3^h-1, so the last valuation is
1+v2(3^(h+1)-1). This is 2 exactly when h+1 is odd, that is, h is even.
This proves case (ii) and exhaustion of the classification.

For the native maps (d,c)=(3,1),(3,-1),(5,1), the one-extra-bit formula
becomes c[d^t+2^i d^(t-i)-2^(t+1)]/(d-2), by the same geometric sums.
The evidence admits all native first-block carries with b<=4 for odd
sources below 2^11, and retains 3x-1 cycles at 5,17 and 5x+1 cycles at
13,17,27. In particular the latter have defect 4 and are not put through
an inapplicable one-extra-bit exclusion.

At heights 8,16,32,64,128,256,512,720, complete case (i) enumeration
has counts 1,5,5,16,40,69,121,172. The eight additional Mersenne cases
give 437 actual originals, all with first boundary descent at most five.
The evidence reconstructs every original from its modular formula and
replays its complete word. This is a finite panel, not a proof of the
same descent bound at untested heights. The classification and exact
support argument are author-recorded.
