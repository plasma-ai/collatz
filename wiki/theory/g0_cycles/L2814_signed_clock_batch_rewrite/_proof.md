---
name: theory/g0_cycles/L2814_signed_clock_batch_rewrite/_proof
desc: "Full signed-clock cancellation, decorated inverse, ordered-partition completeness and positive intermediate ordering."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2814_signed_clock_batch_rewrite/_proof

***

Anchor the source at x with first two exponents e,f, remaining word v,
length K and total A. Put g=e+f-r>=1 and D_t=2^(A-r)-m^(K-1).
The carry expansions, taking C_empty=0 when K=2, are

\[
 C_s=m^{K-2}(m+2^e)+2^{e+f}C_v,
 \qquad C_t=m^{K-2}+2^gC_v.
\]

With alpha,beta as in the statement, direct subtraction gives

\[
 \alpha D_t=\beta D_s+(\beta m-\alpha)m^{K-1},
 \qquad
 y=x-\frac{m^{K-2}2^e H}{\alpha D_t}.
\]

Here use D_s*x=d*C_s and m*x+d=2^e*x_1. This derivation assumes no
integrality of y. The determinants are odd and prime to m. For r<0,
alpha=1 and hence y integer if and only if D_t|H. For r>=0, H=(m-2^r)x_1+d.
If r<=e there is no binary denominator. If r>e, the source's second row
m*x_1+d=2^f*x_2 gives 2^min(f,r)|H. Since g>=1 implies r-e<f and r-e<=r,
this cancels the apparent factor 2^(r-e). The same equivalence D_t|H
follows, including all odd prime powers.

An admitted phase makes all rotated phases integer and odd, with their exact
literal exponents. Their sign is sign(d/D_t). Substitution of x_1=(m*x+d)/2^e
and the determinant identity gives the inverse

\[
 x=\frac{\alpha D_t y+d m^{K-2}
          (\beta(m+2^e)-\alpha)}{\beta D_s}.
\]

Restore the pair, clock r and source phase as decoration. The inverse is
admitted only when its complete source rows are integer, positive where
required, and closed. No assertion concerns an arbitrary target with
arbitrary decoration.

In the ordinary case r=1 gives H=x_1+1 and D_t=(D_s+3^(K-1))/2>0.
The anchor strictly decreases. For r=2, H=1-x_1; when D_t>0 the anchor
instead increases on a nontrivial source, although the presented period
falls. This is why primitive-period rank must precede the maximum guard.
For multiplier 5 and r=2 the expression is x_1+1, not 1-x_1.

## Complete batch reach

Any adjacent-merge sequence partitions the original cyclic word into the
contiguous blocks that survive as final letters. A singleton is unchanged.
A longer block of total B emits some positive g<=B if r>=0, and any
positive g if signed r is permitted. These conditions are also sufficient:
merge a block's prefix at r=0 until two atoms remain, then use r=B-g.
This uses exactly l-1 merges for a block of length l, and K-n overall.

An exact dynamic program records consumed source and target prefixes and
tests each possible next block. Trying every source and target rotation
covers cyclic partitions. This decides reach for a supplied target word;
it does not search an infinite target language.

For d>0, positivity of a word's cycle is equivalent to its full affine
slope m^K/2^A being below 1. Every r=0 prefix merge multiplies the slope
by 1/m. Perform these first, then all final block merges with 2^r<m,
then those with 2^r>m. The slope first decreases and then increases to the
positive target's slope, still below 1. Thus every intermediate rational
cycle is positive. Integer intermediate cycles are not required or implied.

For nonnegative clocks, K>=sum_j max(2,g_j) suffices to emit a supplied
target (g_j): give block j at least max(2,g_j) source letters, then place
any leftovers in a block. Its total is at least g_j. Signed clocks need
only K>=2n, since every block can then have at least two letters and emit
any prescribed positive exponent.

An integer final target must pass its own complete carry cancellation.
Its primitive period can be smaller than the n-letter presentation; rank
is compared to the original source, using that actual period. For example,
repeating a target twice cancels the factor 2^B+m^n from both its carry
and determinant, but leaves the primitive target admission unchanged.

These constructors also admit collapse: any positive ordinary word of
length K>1 can be merged into (2), with target 1 and a decorated inverse.
Positivity and an inverse therefore cannot replace the nonconstancy guard.
