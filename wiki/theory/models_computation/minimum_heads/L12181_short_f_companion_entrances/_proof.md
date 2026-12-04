---
name: theory/models_computation/minimum_heads/L12181_short_f_companion_entrances/_proof
desc: "Complete short F heads, literal parities and original-clock thresholds."
tags: []
sources: []
created: 2026-10-29T22:33:34Z
updated: 2026-10-29T22:33:34Z
---

# theory/models_computation/minimum_heads/L12181_short_f_companion_entrances/_proof

***

Use shortcut T, A=110, B=101, lambda=9/8 and F(x)=5(x+3)/2.
On an actual infinite Z9 source F is an ordinary divergent companion.
An A block followed by an odd source state requires x=11 modulo16;
then F(x)=3 modulo8, the residue for output 110. A B block followed
by an odd state requires x=9 modulo16; then F(x)=6 modulo8, the
residue for output 011. Direct affine composition gives the next F
state in either case. Iteration proves the literal companion path.
Source and companion block clocks are lambda^k. Their affine relation
F(x_k)=(5/2)x_k+15/2, divided by lambda^k, proves completion ratio 5/2.
The source block values increase by more than lambda and bounded block
lengths force divergence of both paths; their normalized positive-map
completions are nondecreasing, so the block limit is the full limit. At a
finite endpoint, the next source odd bit supplies F's integrality and
the final parity; a full actual Z9 future supplies this automatically.

The following are exact affine identities:

| Local source word | Donor b | Complete head H | Local completion price |
| --- | --- | --- | --- |
| BAB | (5x+11)/8 | 1110111 | 5/8 |
| ABAB | (15x+27)/32 | 11110111 | 15/32 |

In each row T_H(b)=F(T_W(x)). The head data (N,O,C) are respectively
(7,6,817) and (8,7,2363). Coefficient and constant comparison proves
the displayed identities. BAB forces x=1 modulo8 and ABAB forces
x=11 modulo32, so the displayed donors are integral.
The target is integral, and a first wrong prescribed parity at an integer
would create a dyadic denominator which subsequent branches cannot remove.
Thus all head bits are literal. The donor is positive: the positive endpoint
cannot be reached from a nonpositive integer under the native positive map.
It shares the actual divergent F future.

If the local source starts at original block j, the original prices are

    (5/8) lambda^j,       (15/32) lambda^j.

The strict inequalities hold exactly for j<=3 and j<=6, respectively.
This pays the complete earlier clock; it is not a new minimum at the anchor.
For example A^3 BAB is excluded at price 1215/2048 by the ABAB row
beginning at block 2. The resulting original donor is
(1215n+3003)/2048. A^3 BBABAB is excluded at price 885735/1048576
by the same row beginning at block 5, with donor
(885735n+3116931)/1048576. Future BB occurrences are unrestricted.

The proof is not an all-depth extension: at j=7 the ABAB price exceeds
one. No inherited inverse head improves this automatically. In the
special A^D BAB construction, the displayed donor is divisible by 3
once the preceding A history has been substituted; its own ancestors
then have only inverse-even edges and lose clock. A different complete
head or supplier is required to pay a later occurrence.



## Native controls

For multiplier m and constant c, the matching formal companion is

    F_(m,c)(x) = (m+2)x/2 + c*m*(m+2)/(2(m^2-8)).

For native 3x-1 the displayed donor offsets change sign, the local prices
remain 5/8 and 15/32, and its control cycles have completion zero.
For native 5x+1 the companion is 7x/2+35/34: ordinary admission is a
different guard, and the two prices are 7/8 and 35/32. In particular the
ABAB price is expanding. The exact changed offsets are recomputed by the evidence;
the 3x+1 guards are never transported to that map.

## Verification record

Author-recorded. The shared evidence checks both exact identities, their strict anchor thresholds and 3,060 complete positive ordinary histories. No independent audit is claimed.
