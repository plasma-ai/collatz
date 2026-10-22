---
name: theory/g2_divergence/L794_word_loop_reciprocal_gluing/_proof
desc: |
  Cutting the feedback cycle at its delay cells proves causality; its
  2-adic contraction gives the reciprocal and concatenation gives gluing.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L794_word_loop_reciprocal_gluing/_proof

**Verification record.** Author argument by Plasma AI, tier 0. The only
arithmetic primitives used are the proved cell equations of L789.

## Causal finite-cell network

A D cell outputs the bit stored from its input at the previous column;
its initial bit is zero. A T cell maps input bit z and carry
c in {0,1,2} to

\[
 y=(z-c)\bmod2,\qquad c'=(3y+c-z)/2.
\]

An addition cell has two input bits and one binary carry. All rules
preserve their stated finite alphabets by L789. The external k-cell
division chain has no feedback and produces V=U/3^k.

At a given column, outputs of all D cells in the loop are already
known from their saved bits. Cutting the loop at these cells leaves
directed paths of T cells and the single addition cell. Evaluate those
paths in order, then store the current input at each D cell and the
new carry at every arithmetic cell. Since w contains a D, there is
no remaining zero-delay cycle. This constructs a unique next column
from the previous finite register and the external input bit. No
absolute column label or target-modulus query is used.

There are a binary delays, k ternary loop carries, k ternary
external-chain carries, and one addition carry. Hence
2^(a+1)3^(2k) is a complete-state upper bound, not a bound independent
of the word. Every elementary relation has radius one on its supplied
path graph. The number of relations evaluated per column depends on
the path length.

## Reciprocal and finite-prefix semantics

With zero initialization, D acts on 2-adic streams by multiplication
by 2, and T by multiplication by 1/3. These linear operators commute
as maps on Z_2, although their internal finite registers need not agree
under a permutation. Therefore w(X)=2^a X/3^k. The addition identity
gives

\[
 X=\frac{U}{3^k}+\frac{2^a}{3^k}X,
 \qquad (3^k-2^a)X=U.                            \tag{1}
\]

The odd coefficient is a unit, proving the asserted output and its
uniqueness. There is also an explicit contraction interpretation:

\[
 X=\sum_{j\ge0}\frac{2^{aj}U}{3^{k(j+1)}}.         \tag{2}
\]

Multiplication by 2^a/3^k raises the valuation of every nonzero
difference by a. For any N-bit prefix, all terms with aj>=N vanish
modulo 2^N, so (2) is a finite exact control of that prefix. The
construction supplies no real-absolute-value bound from this 2-adic
contraction.

## Coordinate gluing

Associate the coordinate vector (a(w),k(w)) to a word by counting its
two letter types. Concatenation gives

\[
 (a(uv),k(uv))=(a(u),k(u))+(a(v),k(v)).             \tag{3}
\]

Consequently the two fixed operations (u,v)->(u,uv) and
(u,v)->(uv,v) implement the two coordinate additions. The determinant
of the pair of coordinate columns is unchanged: det(p,p+q)=det(p,q)
and det(p+q,q)=det(p,q). In particular an initially unimodular pair
remains unimodular. Primitive D and T words may serve as path pieces;
a T-only word is not claimed to be a causal reciprocal loop, and only
words with a>=1 are closed as loops.

The external division chain for a concatenated word is the concatenation
of the two external chains. Close the new feedback path and initialize
all its registers at zero. The preceding causal and reciprocal proof
applies. Thus the graph gluing uses the same two letter types, arithmetic
cells and joining convention at every coordinate step. It neither reads
the conductor 3^k-2^a nor tests its multiplicative order.

This proves semantics of a supplied coordinate recursion. It does not
show that a particular orbit supplies that recursion, that old internal
states transfer unchanged, or that a physical window maps into the next
one. It is a graph grammar with growing paths, not a substitution theorem
for output digit blocks or number-wall tiles. These distinctions preserve
the inventory and window obligations of the research sketch.
