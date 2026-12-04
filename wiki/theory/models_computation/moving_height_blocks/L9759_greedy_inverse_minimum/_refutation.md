---
name: theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum/_refutation
desc: |
  Argument for L9759, with exact native guards and its stated limitations.
tags: []
sources: []
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T12:55:00Z
---

# theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum/_refutation

***

## Exact infinite counterexample

For every integer k>=0 set

\[
\begin{aligned}
x&=10294074479+8589934592k,\\
p&=8685625343+7247757312k=(27x+43)/32,\\
y&=25071123377+20920706406k.
\end{aligned}
\]

The reference forward word from x to y is

\[
w=(1,1,1,2,1,2,1,2,1,2,1,2,2,2,2,1,2,1,2,2,1),
\]

of length 21, total valuation 32 and carry C_w=29867872355.
The companion word from p to y is

\[
v=(1,1,1,1,1,1,1,1,1,1,1,1,2,2,1,4,3,3),
\]

of length 18, total valuation 27 and carry C_v=412774729.
They satisfy

\[
2^{32}y=3^{21}x+C_w,\qquad
2^{27}y=3^{18}p+C_v,\qquad 32p=27x+43.
\]

In particular 0<p<x. Exact word recurrence gives the displayed carries.

## Native guards for the entire progression

At k=0, reverse both words by n -> (2^a n-1)/3. Each intermediate is
positive odd. For a reverse prefix of length i and total valuation A_i,
the endpoint increment 2*3^21 k changes that intermediate by

\[
2^{A_i+1}3^{21-i}k.
\]

This is an even integer at every prefix of both words. Thus all
intermediates remain positive odd for every k>=0 and every valuation
is exact, not just formally affine.

The reversed reference word chooses valuation 1 at an input 2 mod 3,
and valuation 2 at an input 1 mod 3. These are exactly the least positive
inverse valuations. Each reference input before its final inverse edge
has increment divisible by 3, so the same greedy choices hold throughout
the progression. No step requiring an inverse of a multiple of 3 occurs.

The minimum over the 21 proper reverse-prefix intercepts is 15441111719;
the minimum over their increments is 12884901888. Both occur just
before x. Consequently every proper reference ancestor is at least
(3x+1)/2>x, while the final one is x. These two finite minima can be
recomputed directly from w and y(0); the evidence checks every prefix
and retains both input words in its assets.

The greedy minimum at D=21 is therefore x, but m_21(y)<=p<x by the
18-edge companion. This refutes the stated universal pruning rule.
It does not assert that p is the absolute minimum.

## Positive consequence at the actual boundary

All sources in the family have bit length at least 34, whereas the
reference word has total valuation 32. Its common endpoint y occurs
strictly inside the actual first block. The proper reference points
are all above x, so there is no earlier ordinary descent on this prefix.
The original has r=v2(x+1)=4 and b=1 and hence lies on the exact
first-run plateau of the preceding construction.

Let T be the odd count of the actual first block. Append its actual
tail from y to B(x) to both words. The companion p reaches B(x) in
T-3 edges, proving m_T(B(x))<x on this unbounded family. At k=0,
T=22 and B(x)=18803342533>x: this is a merger certificate without
first-boundary descent.

The strict ratio uses 3^3/2^5=27/32<1. Replacing 3 by 5 gives
125/32>1, so this particular source inequality does not exclude the
native 5x+1 cycles. Sign-reversed algebra still requires native positive
guards and cannot be used to remove the 3x-1 cycle minima.

**Repair.** Keep both inverse paths and their exact carry difference.
The [[theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut/_index|paired-source transition gives a safe remaining-depth cut]], while discarding every temporarily larger companion is unsound.
