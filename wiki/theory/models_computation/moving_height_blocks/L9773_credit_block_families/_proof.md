---
name: theory/models_computation/moving_height_blocks/L9773_credit_block_families/_proof
desc: |
  Explicit unbounded native classes respectively pay and fail the first-block ternary-credit comparison.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/models_computation/moving_height_blocks/L9773_credit_block_families/_proof

***

## An unbounded paid cell

For odd h>=5 let x=(2^(h+2)-5)/3. It is odd and has height h.
Its valuation-two first edge ends at 2^h-1. The next h-1 edges
have valuation one, so the first crossing is at valuation sum h+1:

\[
B(x)=2\,3^{h-1}-1,\quad T_1=h,\quad A_1=h+1.
\]

Writing m=(h+1)/2, the elementary identity v3(4^m-1)=1+v3(m)
gives r(x)=v3(h+1), while r(B(x))=h-1. Thus 3^r(x)<=m.
As x>2^h,

\[
\Phi(B(x))<4\,3^{h-1},\qquad
\Phi(x)>\frac{2\,4^h}{h+1},\qquad
\frac{\Phi(B(x))}{\Phi(x)}
 <\frac23(h+1)(3/4)^h\le\frac{243}{256}<1.
\]

The last upper envelope equals 243/256 at h=5 and decreases,
since the ratio of successive terms is 3(h+2)/(4(h+1))<1.
Members with h=5 modulo 6 lie in E={x=5 modulo 12}. Their
endpoint/source size ratio exceeds one and tends to infinity. Their
first successor is nevertheless smaller than x. This is a new
credit comparison, not a new ordinary-price merger family.

## An unbounded unpaid cell inside E

Let k>=1 be odd and x=6*8^k-7. Its height is 3k+2. After
i of its first k pairs (2,1), the native value is

\[
n_i=6\,9^i8^{k-i}-7.
\]

For i<k, direct substitution gives exactly valuations 2 and 1.
At i=k, n_k+1=6(9^k-1) has binary valuation 4: for odd k,
v2(9^k-1)=3. Thus three more one-valuation edges cross the height,
and

\[
B(x)=\frac{81\,9^k-85}{4},\quad T_1=2k+3,\quad A_1=3k+3,
\quad r(x)=1,\quad r(B(x))=4.
\]

For k>=5, B(x)>20*9^k and x<6*8^k, whence

\[
\frac{\Phi(B(x))}{\Phi(x)}>
\frac{100}{243}(81/64)^k
\ge\frac{100\,3^{15}}{2^{30}}>1.
\]

The ratio is unbounded. Pair endpoints have credit one and strictly
increasing size, under n to (9n+7)/8. Each valuation-two midpoint
has Phi ratio greater than 27/16 relative to the preceding pair
endpoint. The final three valuation-one edges decrease Phi, but even
their last value exceeds Phi(x). Therefore no prefix of this first
block has smaller original Phi. Other incoming sources are not excluded.

For k=5, x=196601 and B(x)=1195721; their Phi ratio is
1429748709841/1043602736427. A smaller-Phi prefix occurs inside
its second block, whereas its first endpoint payment is at boundary
three. These latter facts are finite replay statements, not parameter
bounds. The repeated pair corresponds to shortcut letter 101. Its
eventual exit does not in itself pay the original price.

## A boundary reset after a long decreasing prefix

For odd k>=3 let x=2^(2k)-1. The first 2k-1 valuations are one.
The next valuation is 1+v2(9^k-1)=4. As the original height
is 2k-1, this is precisely its first block and

\[
B(x)=\frac{9^k-1}{8},\quad T_1=2k,\quad A_1=2k+3.
\]

Both x+1 and B(x)+1 have ternary valuation zero. Consequently
the Phi ratio is ((9^k-1)/(8(4^k-1)))^2, greater than one
for k>=3 and unbounded. This is compatible with the first prefix
already paying: a raw endpoint price can lose credit, whereas an
incoming-envelope witness persists by L9771.
