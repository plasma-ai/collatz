---
name: theory/models_computation/source_elimination/L5480_uniform_packet_companion/_proof
desc: "A fixed inverse prefix followed by a repeated negative-cycle word cancels the packet expansion exactly."
tags: []
sources: []
created: 2026-10-26T19:36:00Z
updated: 2026-10-26T19:36:00Z
---

# theory/models_computation/source_elimination/L5480_uniform_packet_companion/_proof

***

This is the author-recorded proof of
[[theory/models_computation/source_elimination/L5480_uniform_packet_companion/_index|L5480's uniformly contracting packet family]].

Put U=9^l C. For 0<=i<=l the packet values are

    n_i=9^i(n+5)/8^i-5.

For i<l, n_i+5 is divisible by 16, so the next three literal letters
are OOE. At i=l, n_l=2U-5. The guard U=639 mod2048 implies U=31 mod32,
so the next letters are OE and the endpoint is

    Y=(3U-7)/2,   Y=955 mod1024.

The ten-letter word v=OOEOOEEOEE is the parity word of 955:

    955, 1433, 2150, 1075, 1613, 2420, 1210, 605, 908, 454, 227.

It is therefore the parity word of every positive integer in that binary
class. Its affine formula is T_v(x)=(243x+383)/1024. The full forward
word w=(OOE)^l OE v has t=3l+12 letters, q=2l+6 odd letters and endpoint

    Z=(729*9^l C-935)/2048
     =3^(2l+6)(n+5)/2^(3l+12)-935/2048.                 (1)

Use the fixed inverse prefix u0=OEEEOEOEEOO. Starting at the shadow
-935/2048, its successive shadow values are

    -653/1024, -653/512, -653/256, -653/128, -239/64,
    -239/32, -85/16, -85/8, -85/4, -29/2, -10.         (2)

Every odd inverse in (2) is legal modulo three. At every such letter the
coefficient of n+5 in (1), transported along the inverse prefix, still
has a positive power of three. The actual value has the same residue
modulo three as its shadow. Starting from the positive integer Z, each
E produces a positive even integer and each legal O produces a positive
odd integer. This proves literal integrality and parity, not just a formal
affine identity. The eleven-letter prefix has five odd inverses and ends at

    X0=3^(2l+1) C-10.                                 (3)

The inverse word OOE sends a value X to

    (8X-10)/9=(8/9)(X+10)-10.

Its shadow follows -10 to -7 to -5 to -10. Starting from (3), all its
odd inverses are legal while the coefficient retains a positive power of
three. After l-1 repetitions the value is

    X=27*8^(l-1) C-10.

Two more odd inverses are legal and give

    (4X-5)/9=12*8^(l-1) C-5=(3n-5)/4=p.               (4)

There have been 2l+5 odd inverses in total, one fewer than q; no congruence
on n modulo three was needed. The inverse word has 3l+10 letters, so
its reversal is a literal forward word from p to Z. Since l>=1 and C>=1,
n>=11. Equation (4) is a positive odd integer and p<3n/4. This proves
the stated unequal-time merger.

The mechanism can also be seen by completing one more E and O in the
inverse direction. The companion becomes n-2. Those last two inverse
letters undo the first two forward steps from n-2 to (3n-5)/4. Keeping
the latter endpoint gives a fixed contraction instead of a constant
integer decrement.

For the rank assertion, 3|n implies v3(n+1)=0, so rho(pi(n))=n+1.
For every positive odd p, the definition gives

    rho(pi(p))=(p+1)(2/3)^v3(p+1)<=p+1.

Consequently rho(pi(p))<3(n+1)/4. The certificate's two clocks total
6l+22, and 3l+1<=log2(n+5). Thus its length is O(1+log n), uniformly
over the unbounded packet parameter. This is a genuine parameterized
rule, not an inference from a bounded list of packet lengths.

The sign and multiplier enter (1), (2) and the inverse O guard x=2 mod3.
For 3x-1 the inverse guard is x=1 mod3 and the inverse formula is
(2x+1)/3; for 5x+1 they are x=3 mod5 and (2x-1)/5. The certificate is
not a rule for either map. Their nonabsorbing control cycles retain
positive mass under native literal transport.
For example, l=1, C=71 gives n=1131, p=847 and clocks 15 and 13.
Their native values are 8 and 223 for 3x-1, and 2702 and 324 for 5x+1.
Other parameters can have native coincidences; no exclusion of those is used.
