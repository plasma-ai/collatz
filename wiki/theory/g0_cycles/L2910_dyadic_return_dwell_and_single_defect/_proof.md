---
name: theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/_proof
desc: "Short homogeneous contexts have only linearly many possibilities, ordinary spacing forbids repetition, and a complete finite remainder excludes one exceptional R return."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/_proof

***

The affine maps of the three physical words are

\[
 P(h)=(9h+5)/8,\quad Q(h)=(27h+19)/32,
 \quad R(h)=(27h+31)/32.                                      \tag{1}
\]

Every arrow below retains its ordinary integer source, exact physical
valuations, actual intermediate states and first-return condition.

## Narrow source interval and homogeneous contexts

A hole is strictly larger than 4b/3: its 3h+1 is 2 modulo four,
so the threshold 3h+1>=4b implies 3h+1>=4b+2. A P source has
P(h)<2b, and a Q source has intermediate (9h+5)/4<4b. Thus every
source of a P or Q edge belongs to

\[
                  4b/3<h<(16b-5)/9.                           \tag{2}
\]

The ratio of any two such sources is less than 4/3.

Put alpha=log(9/8) and ell=log(4/3). The homogeneous logarithmic
increments of P and Q are alpha and alpha-ell. Their positive
affine errors satisfy

\[
 0<\log(1+5/(9h))<1/b,\qquad
 0<\log(1+19/(27h))<1/b.                                      \tag{3}
\]

Consider L consecutive P/Q edges whose L+1 boundary states are
all sources of P/Q edges. Subtracting the accumulated errors from
log(h_t/h_0) shows that the homogeneous walk

\[
             X_t=t\alpha-q_t\ell\quad(0\le t\le L)             \tag{4}
\]

has range less than ell+L/b; here q_t counts Q among the first t
letters. The restriction on the final state is why the last endpoint
of a maximal P/Q path will be omitted in the counting argument.

## At most L+1 words in the thin strip

Suppose the L+1 circular residues t alpha modulo ell have pairwise
circular distance greater than eta=L/b. For any walk (4) in a
strip of width ell+eta, choose an index j where its minimum occurs
and subtract X_j. All the residues then have a unique representative
in [0,ell+eta], except those in the short arc [0,eta], which could
have two. The residue at j is zero and must use representative zero.
The spacing hypothesis excludes every other residue from that arc.
Thus j determines every height and hence every letter. There are
at most L+1 possible words.

For 1<=d<=L, the nearest multiple k ell to d alpha has 0<=k<=d.
Their difference is

\[
 d\alpha-k\ell=(2d+k)\log3-(3d+2k)\log2.
\]

Apply the stated L328 estimate with denominator q=2d+k<=3L.
Since log2>1/2, the circular separation is strictly greater than

\[
               \frac{1}{720(3L)^{14}}.                         \tag{5}
\]

This is a deliberately weakened consequence of its exponent 14.3;
multiplication by q log2 first gives exponent 13.3 on q.

Take L=ceil(H/3). For H>=128 the inequality needed in (5) is

\[
                 2^H>720\,3^{14}L^{15}.                        \tag{6}
\]

At H=128 it is the exact integer comparison
2^128>720 times 3^14 times 43^15. At each subsequent height L
stays the same or rises by one. The exact comparison
2 times 43^15>44^15 implies 2L^15>(L+1)^15 for every L>=43.
Consequently the ratio in (6) increases at every height. This
proves the infinite range without extrapolating a graph census.

For 6<=H<=127 the checker instead counts the complete thin-strip
language exactly. It uses the wider rational multiplicative strip

\[
       \frac{\max \exp X_t}{\min \exp X_t}
          \le\frac{4b}{3(b-L)},                               \tag{7}
\]

which contains the actual strip because exp(L/b)<=b/(b-L).
Starting at one, recursively multiply by 9/8 or 27/32, discarding
a prefix only when its maximum/minimum ratio already exceeds (7).
An extension cannot reduce that ratio, so the recursion is complete.
At each of these 122 heights it yields exactly L+1 words.
This finite calculation uses rational arithmetic only.

## Ordinary spacing bounds the path length

Two different occurrences of the same physical context with k odd
steps and exponent sum a satisfy

\[
                2^a(h'_L-h_L)=3^k(h'_0-h_0).                  \tag{8}
\]

Ordinary integrality and coprimality force 3^k to divide the
terminal difference. The P/Q block words form a prefix code, so
equal block contexts give exactly the same physical context.
Here k>=2L and

\[
                    3^{2L}>2^H=b,                             \tag{9}
\]

because L=ceil(H/3) and 9>8. Distinct endpoints in (2) differ by
less than b. They therefore cannot have the same length-L context.
Equal endpoints at different path positions would create a literal
P/Q cycle, which L2280 excludes. Thus all the relevant contexts
are distinct.

A path of N edges has N-L length-L contexts ending before its last
endpoint. If N>2L+1, this is more than L+1, contradicting the
strip count. Therefore

\[
                         N\le2\lceil H/3\rceil+1.              \tag{10}
\]

The small heights 0<=H<=5 are checked directly on their complete
finite hole graphs. Their longest P/Q paths have respectively
0,0,0,0,1,1 edges, so (10) holds there too. These levels also
show that any P/Q edge has H>=4.

## Effective bounds in the presence of R defects

In a primitive literal P/Q/R cycle, let r count R returns and N
count all return edges. L2280 gives r>=1. The r intervening P/Q
runs each obey (10), including empty runs. Hence

\[
 N\le r(2\lceil H/3\rceil+2),\qquad
 K\le3N\le r(2H+10).                                         \tag{11}
\]

Every physical odd state in such a cycle is greater than 3b/4.
This is immediate for holes and for the new odd intermediates of
P and Q. In R, the first intermediate is (3h+1)/2>2b and the
second is (9h+5)/16>3b/4.

Let a be the smallest physical odd state and E the full exponent
sum. Multiplication of the ordinary rows gives

\[
 0<\Lambda=E\log2-K\log3
   =\sum_i\log(1+1/(3x_i))<K/(3a).
\]

L328 gives Lambda>log2/(360 K^(133/10)), so
a<(120/log2)K^(143/10)<174K^(143/10). The elementary comparison
log2>56/81>20/29 proves the last constant. Therefore

\[
 b<232K^{143/10},\qquad H<8+(143/10)\log_2K,
 \qquad K<r(26+(143/5)\log_2K).                                \tag{12}
\]

There is an explicit nonimplicit version:

\[
                         K<128r\log_2(4r).                    \tag{13}
\]

To see this put u=log_2(4r)>=2 and B=128ru. Since log_2 u<=u-1,
log_2 B<=2u+4. The function
F(x)=x-r(26+(143/5)log_2 x) is increasing for x>=B>=256r,
using log2>1/2. At B its value divided by r is at least
(354u-702)/5>=6/5. Thus (12) forces x<B.
For each fixed r, (12)--(13) also bound H effectively. They do
not bound r over all hypothetical cycles.

## Complete exclusion when r=1

For r=1, (13) gives K<256. Equation (12) then gives H<122.4,
so H<=122. Write the cyclic return word starting at its sole R
as R W, where W has n P/Q letters. By (10), n<=83.

For n>=1, (10) also implies

\[
 H\ge H_{\min}(n)
   :=\max\bigl(4,\lceil(3n-7)/2\rceil\bigr).                  \tag{14}
\]

The first n-1 letters of W have n boundary states, all sources of
P/Q edges. They therefore belong to the complete rational-strip
language (7) with L=n-1 and b=2^(H_min(n)). Using this smallest b
only widens the admissible strip. Append either possible last
letter. When n=0 the only candidate is R itself.

This describes an exact finite superset of every possible ordinary
cycle word with one R. The evidence enumerates it for 0<=n<=83,
retaining every candidate with K<256 and positive conductor.
It composes the full affine word R W and tests the full divisibility

\[
                  2^E-3^K\mid\rho(RW).                        \tag{15}
\]

The complete superset has 7031 words, of which 5910 have positive
conductor. No candidate satisfies (15). No real admissibility condition is
used to reject a candidate in this final step; any extra words
in the strip superset are tested too. Positive integer closure
requires (15), so the complete finite remainder proves r!=1.
The evidence recomputes both the candidate language and every
numerator; the result is not a cached search conclusion.

## Exact obstruction to forgetting the decorations

The P/Q context argument cannot simply merge Q and R into one
same-slope symbol. At H=8 the literal first returns are

\[
 439\to659\to989\to371\quad(Q),\qquad
 467\to701\to263\to395\quad(R).
\]

All endpoints are holes prime to three. The Q intermediates are
new odd vertices; the R lower intermediate is an old non-hole.
Despite equal physical counts (3,5),

\[
          32(395-371)-27(467-439)=12.                           \tag{16}
\]

Their terminal difference 24 is not divisible by 27. Thus equal
homogeneous skeletons do not give (8). A repaired count must keep
every Q/R decoration, or bound the actual nonzero carry correction.
This is a literal finite-path obstruction, not a counterexample
to a claim restricted to complete ordinary cycles.

The usual 3x-1 and 5x+1 cycles remain intact in the evidence.
L2280's exclusion and the positive-error/sign equations here are
specific to these 3x+1 return words. Ordinary integrality enters
at (8), and full ordinary closure enters at (15); rational words
and independent incoming/outgoing values cannot replace either.

The surviving whole-target gap is explicit: arbitrary R count,
unrestricted other return words, and their joint full-conductor
integer closure are not excluded. The bounded P/Q compression
and one-defect exclusion are available inputs to that problem.
