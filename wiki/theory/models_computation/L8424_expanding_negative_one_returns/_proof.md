---
name: theory/models_computation/L8424_expanding_negative_one_returns/_proof
desc: "An expanding chart has two infinite return families and two additional returns whose full cyclic output stays below actual source peaks."
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# theory/models_computation/L8424_expanding_negative_one_returns/_proof

Use T(x)=x/2 on even integers and (3x+1)/2 on odd integers.
A word records the branch before each shortcut step. Its affine map is
(A*x+C)/D, where D=2^p and A=3^k for length p and odd count k.
Reading a one replaces (A,C) by (3A,3C+D); either letter doubles D.

For a positive ordinary closed source, multiplying its step ratios gives
2^p=product over odd rows x of (3+1/x). If it is nonterminal, all its
odd rows exceed one, hence 2^p<4^k and 2k-p>0. Every construction below
preserves total p and k, including repeated source traversals. It also
preserves the literal offset +1. Once the complete physical output closes,
its positive carry and 2^p>3^k make its fixed point positive. The preserved
strict excess excludes every repetition of the terminal two-cycle. Equal
total type need not mean equal primitive period.

## Expanding chart and two infinite families

Use F(x)=(5x+1)/4=-1+(5/4)*(x+1). The slope exceeds one: F(t)>t
for positive t. The height payment will be an actual later source peak.

At the minimum m of a hypothetical ordinary nonterminal cycle, m is odd
and m=3 mod 4: otherwise the two-step value (3m+1)/4 is smaller than m.
Consequently F(m) is an integer and

    0 < F(m) < (9m+5)/4 = T^2(m) <= M.

This supplies a starting chart from the original source. It does not
supply its complete return or prove later output heights.

The native block is N=1 -> 1. For every r>=0 there are two return families:

    A_r = 11000 (10)^r 0   ->   00 (10)^r 1100;
    B_r = 11 (01)^(r+1) 00 ->   01 (10)^r 1100.

Spaces only separate factors. All these source blocks start with 11.
Let Q=4^r and R=3^r. Their exact affine triples are

| Block | A | Source C | Output C | D |
| --- | --- | --- | --- | --- |
| A_r | 9R | 32Q-27R | 56Q-36R | 64Q |
| B_r | 27R | 32Q-9R | 56Q-18R | 64Q |

In either row 4*C_out=5*C_in+D-A, exactly the identity T_u F=F T_w.
This proves the families for every r, not only the tested parameters.

In a cyclic word over N and these returns, every boundary has two
following source ones. The full guard for a block w is its literal word
w11. Its least residue is -C_(w11)*A_(w11)^(-1) modulo 2^(length(w)+2).
It pays F at both endpoints, hence every output parity. The next block
supplies the two ones at the final cyclic join as well. Examples are

    N: 7 mod 8;
    A_0: 163 mod 256;       B_0: 139 mod 256;
    A_1: 899 mod 1024;      B_1: 299 mod 1024.

For the heights put S(t)=(9t+5)/4, the actual source row after the
initial two ones. Every ordinary boundary t is at least three.

For A_r the output first divides F(t) twice, reaching
z_0=(5t+1)/16>=1. Each 10 pair replaces z by (3z+1)/4, moving it
toward one, so 1<=z_j<=z_0<t. The final two odd steps have largest
value S(z_r)<S(t). The intermediate odd values, the initial F(t),
and every division are also below S(t).

For B_r the first output 01 reaches z_0=(15t+11)/16. Here t>11
is enough to give 1<z_0<t and the same bound. This threshold is paid
by the ordinary source guard: all B_r start with 11010, so t=11 mod
32. The value 11 fails every full B_r11 guard. For r>=1 its sixth
source bit is wrong; for r=0 the following two bits at T^6(11)=5
are 10 rather than 11. Hence an ordinary B_r input is at least 43.

For N, both its initial F(t) and its endpoint F(T(t)) are below the
actual source two-odd-step values at those boundaries. Those source rows
may lie in the next block. They are still rows of the same original
cycle. This is why expansion at the chart boundary is permissible.

## Additional returns and the denominator-thirteen calibration

The same chart also accepts

    C = 110011000100         -> 000111100100;
    J = 11011011010000111100 -> 01001111010011110100.

Both start with 11, so they may be added to the same cyclic language.
Their full guards and affine data are

| Block | Guard | A | Source C | Output C | D |
| --- | --- | --- | --- | --- | --- |
| C | 7059 mod 16384 | 243 | 887 | 2072 | 4096 |
| J | 3871739 mod 4194304 | 177147 | 1370087 | 1930466 | 1048576 |

For C compare every output prefix after F with source prefix two,
(9t+5)/4. For J use source prefix eight, (729t+1085)/256.
Writing a source comparator as a*t+b and an output prefix as c*t+d,
all the comparisons have a>c, and their exact largest thresholds are

    C: max (d-b)/(a-c) = 169/83 < 3;
    J: max (d-b)/(a-c) = 149689/50139 < 3.

The displayed words and affine recurrence give all thirteen and twenty-one
prefix comparisons respectively. Ordinary inputs start with 11 and are
at least three, so every row is below the indicated original source row.

This proves strict whole-maximum descent for every positive ordinary
cyclic source over N, all A_r, all B_r, C and J. The full identities
close it without a residual. The source contains 11, so it is not terminal;
its ordinary positive excess is strict and is preserved by the output.
Thus the output is nonterminal too. It is a complete conditional exclusion
language, not a universal selection theorem.

The 24-letter word

    R=111100111111011011010000

is a rotation of N^4 J. At source phase 179/13, F gives 227/13.
The source has minimum 131/13, maximum 2786/13 and primitive type
(24,15). The output has minimum 227/13, maximum 1202/13 and primitive
type (8,5); its emitted word is three traversals of that primitive cycle.
The total type is preserved. The minimum increases while the maximum
decreases. The least-minimum obstruction at 131/13 is therefore
unaffected. This whole-maximum language covers the factor 111100 and
the complete R.
## Controls and standing

This is an author-recorded conditional proof, tier 0. No independent
verification or universal source-selection theorem is asserted. The
construction needs a complete cyclic decomposition, not isolated residue
representatives. Rational calibrations use their original reduced
denominators; clearing them changes the offset and proves no unit integrality.
At offset -1 the native negative template becomes a positive fixed
template, so the strict unit height argument does not exclude its cycles
through 5 and 17. At multiplier five the native chart commutation fails;
the cycles through 13 and 17 remain. Terminal repeats have excess zero.
The rational cycles 19/5 and 5/7 remain controls.
