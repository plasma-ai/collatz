---
name: theory/g0_cycles/L2913_guarded_integral_domino_bound/_proof
desc: "A jointly integral two-row expansion, ordered arithmetic branches and forced domino slots give a complete effective context bound."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2913_guarded_integral_domino_bound/_proof

Use the [claim's](_index.md) notation. All physical states and all
auxiliary endpoints in the proof are ordinary integers.

## An integral expansion with distinct endpoints

Every hole source of a word (1,k,1^r), k>=2, is three modulo
eight, since its first two valuations make 9h+5 divisible by eight.
Thus w=(h+5)/8 is integral. Direct composition gives

| Label | Row on w | Necessary integral input residue |
| --- | --- | --- |
| P | 9w/8 | 0 modulo 8 |
| R | (27w+7)/32 | 27 modulo 32 |
| V | (81w+5)/64 | 11 modulo 64 |

Set A(w)=(9w+5)/8 and B(u)=(9u-5)/8. Then

\[
                         B(A(w))=(81w+5)/64.                  \tag{1}
\]

For a V source w=11+64q, q>=0, its inserted value is
u=13+72q. Both rows in (1) are integral, u=5 modulo eight,
and w<u<V(w). Physical hole coordinates are zero or three
modulo eight, so inserted nodes cannot coincide with them. A is
injective, so inserted nodes are also pairwise distinct. A primitive
physical cycle therefore expands to a closed set of n distinct
integer endpoints. Its minimum a and maximum z are unchanged.
Auxiliary endpoints are not asserted to be physical odd iterates.

This is stronger than a formal replacement by PP. On the original
h coordinate, V and PP have equal totals K=4,E=6, but carries
125 and 85. Their output difference is 5/8. The replacement by
AB preserves the actual endpoints and supplies an integer middle.

## Arithmetic order and a mechanical skeleton

All up rows P,A,B increase their actual inputs. They are also
collectively increasing on their disjoint residue classes:

| Input | 8j | 8j+3 | 8j+5 | 8j+8 |
| --- | --- | --- | --- | --- |
| Row | P | A | B | P |
| Output | 9j | 9j+4 | 9j+5 | 9j+9 |

The actual A inputs, eleven modulo 64, are disjoint from the
R inputs, 27 modulo 32. Every actual R row decreases its input.
Put delta=4a-3z. The hypothesis gives
delta=(4a_h-3z_h+5)/8>=3. The input and output separations are

\[
 \min R\text{ input}-\max\text{ up input}
 \ge\frac{32a-7}{27}-\frac{8z+5}{9}
 =\frac{8\delta-22}{27}>0,
\]

\[
 \min\text{ up output}-\max R\text{ output}
 \ge\frac{9a-5}{8}-\frac{27z+7}{32}
 =\frac{9\delta-27}{32}\ge0.
\]

Even when the last bound is zero, actual outputs are distinct.
Both groups preserve order. If c counts R rows, the sorted
successor permutation is j maps to j+c modulo n. Both groups
occur, since a closed positive cycle cannot strictly increase or
strictly decrease everywhere. Primitivity gives gcd(n,c)=1.

The binary skeleton, with R coded one and all up rows zero, is
therefore mechanical of slope gamma=c/n. Its length-l windows
number at most l+1, each with at least floor(gamma*l) R rows.
These facts follow directly from the coding
floor((i+1)c/n)-floor(ic/n), including its cyclic intercepts.
Each up row has multiplier 3^2 and denominator 2^3; R has
multiplier 3^3 and denominator 2^5. Thus

\[
                         K=2n+c,\qquad E=3n+2c.              \tag{2}
\]

## Frequency and size are supplied by ordinary closure

Let m be the least physical state. The smallest possible P
source is h=59. An R source is at least 211 and its old landing
at least 119; a V source is at least 83 and its landing at
least 47. Hence m>=47. The cycle product and the exact
comparisons 3^53>2^84 and 142^5<2^8*47^5 give

\[
 \frac{84}{53}<\log_2 3<\frac EK
 \le\log_2(3+1/m)\le\log_2(3+1/47)<\frac85.
\]

Using (2), this is

\[
                         9/22<\gamma<1/2.                    \tag{3}
\]

Thus R rows are isolated and every up run has length one or two.
Each V=AB fills a whole double-up run. Such a run is either PP
or AB; every singleton up run is P. There are exactly n-2c
possible double-up slots, without any sparsity assumption on V.

Every physical state from a source coordinate w is at least
(9w-5)/2. Since a>=8, m>4a. Writing Delta=z-a, the guard
gives a>=3Delta+3. Distinct integer endpoints give Delta>=n-1.
Consequently

\[
 m\ge(27n-5)/2,\qquad\Delta<a/3<m/12.                       \tag{4}
\]

For n>=1024, m>=27643/2. The exact comparison

\[
                 (3\cdot27643+2)^{241}<2^{382}27643^{241}
\]

and the product bound give E/K<382/241. Hence

\[
                         \gamma<41/100,\quad K<(241/100)n.   \tag{5}
\]

Qualified L328 and positive unit forcing give
log2/(360K^(133/10))<E log2-K log3<=K/(3m).
As log2>1/2, m<240K^(143/10). Combining with (4),

\[
                              \Delta<20K^{143/10}.             \tag{6}
\]

## Count all decorations, including the negative carry

Consider a binary length-l window containing r R rows. Because
there is no RR, its number of adjacent up pairs wholly inside is
l-2r+1-I(first is up)-I(last is up). At most the two subtracted
boundary indicators can contribute further full pairs crossing
the window boundary. Thus the number of double-up slots meeting
the window is at most

\[
                    l-2r+1\le l-2\lfloor9l/22\rfloor+1.       \tag{7}
\]

An extended binary window of length l+2 determines all these
slots, including boundary-crossing AB pairs. It has at most l+3
possible contexts. Each meeting slot has at most two decorations,
PP or AB. Therefore the full decorated language satisfies

\[
             p(l)\le(l+3)2^{\,l-2\lfloor9l/22\rfloor+1}.       \tag{8}
\]

If two starts have the same full context, subtract their affine
rows to get 2^F(y-y')=3^J(x-x'), where
J>=2l+floor(9l/22). The terminal endpoints are distinct
integers; their difference is a nonzero multiple of 3^J. Hence

\[
                      \Delta\ge3^{2l+\lfloor9l/22\rfloor}.     \tag{9}
\]

The negative B carry cancels in this subtraction. Neither a
binary skeleton alone nor rational endpoints supply (9).

## Complete effective tail

Suppose n>=2^34 and choose s with 2^s<=n<2^(s+1).
For s=34,...,38 choose l from the table; for each further
increase of s by five, increase l by 22.

| s | l | floor(9l/22) | d=l-2 floor(9l/22)+1 |
| --- | --- | --- | --- |
| 34 | 137 | 56 | 26 |
| 35 | 142 | 58 | 27 |
| 36 | 145 | 59 | 28 |
| 37 | 150 | 61 | 29 |
| 38 | 153 | 62 | 30 |

The exact evidence checks in every base row

\[
 (l+3)2^d<2^s,\qquad
 100^{143}3^{10(2l+\lfloor9l/22\rfloor)}
          >20^{10}(241\,2^{s+1})^{143},\qquad l+2<2^s.         \tag{10}
\]

Under (s,l) maps to (s+5,l+22), the spacing weight grows by
53 and d by four. The second inequality propagates because
3^530>2^715. The first propagates because its left factor is
16(l+25)/(l+3)<32 for l>19, while the right factor is 32.
The window-length condition propagates as well.

The first inequality in (10) forces repeated full contexts;
the second, (5) and (6) make their spacing in (9) impossible.
Thus n<2^34. From (3), K<(5/2)n<5*2^33. The published
all-m floor, with its separate qualification on the claim card,
then excludes this guarded family.

## Controls and the exact remaining gap

A rational cycle at H=8 with label word
VRPRPPRPRPR has K=29,E=46, full conductor
1738366812781 and carry 607149092993879. Its literal returns,
strong guard, t>=1 and 64X^5<243(m+1)^8 all hold. Its
expanded ABRPRPPRPRPR word has n=12,c=5 and rank rotation.
Its values are rational, including the auxiliary middle point;
it is not an ordinary cycle and supplies no integer spacing.

For a control outside the guard, take the length-61 mechanical
binary word floor(25(i+1)/61)-floor(25i/61), exchange positions
2 and 3 with zero-based indexing, and replace its initial PP by
V. At H=12 the rational fixed cycle has K=147,E=233 and
conductor

    100215470057906355436149411528249268366177189165848154207107510496805.

It has literal first returns, min t>200, minimum physical state
above 3200 and the same size inequality. It is primitive, but
4a_h-3z_h<0 and its expanded ranks do not rotate. The exact
recipe and every physical and auxiliary row are reconstructed
by the evidence. This refutes a rational geometric supplier of
the guard, including the t>=1 and size relaxations; an integer-only
supplier remains open.

For 3x-1 the positive logarithm defect has the opposite sign.
For 5x+1 the rows, residues and logarithm premise change. The
evidence preserves the known positive cycles through 5 and 17
for 3x-1 and through 13 and 17 for 5x+1. No exclusion of those
maps, of unguarded P/R/V cycles, or of larger alphabets follows.
