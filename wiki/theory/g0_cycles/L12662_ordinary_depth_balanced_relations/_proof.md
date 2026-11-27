---
name: theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_proof
desc: "Ordinary binary sources force same-depth balanced relations, with following-depth count balance at a larger explicit threshold. Argument and exact scope."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:32:47Z
---

# theory/g0_cycles/L12662_ordinary_depth_balanced_relations/_proof

***

An all-two ordinary word has only the fixed point one, so a source in
the statement has a one cut. Use its source coordinates. L12358 supplies
positive odd integers u_j=5 mod6 and

    3^s_j u_j+1 = 2^(2s_(j+1)-1) u_(j+1).

Let H be the maximum log multiplier of a cyclic interval of the original
word, including the empty interval, and Lambda=A ln2-K ln3. Full closure
of x_next=(3/2^e)(x+1/3) gives

    x_j = sum_(ell=1)^K exp(h_(j,ell)) / [3(1-exp(-Lambda))],
    x_max <= K exp(H)/[3(1-exp(-Lambda))].

The h_(j,ell) are the gains on the ell rows ending at j. Since
1/(1-exp(-Lambda))<=1+1/Lambda and Lambda>(2K)^(-14),

    x_max < (2^15/3) K^15 exp(H).                         (1)

The source product also gives
2^A=product(3+1/x_i)<=(10/3)^K<2^(7K/4), since x_i>=3.
Thus q=2K-A>K/4. The strict last inequality follows by fourth powers.

First disregard depth. Since twos have multiplier below one and there
are q ones, H<=q ln(3/2). Equation (1) and u_j<x_max/2 give

    sum u_j < (2^14/3) K^16 (3/2)^q.

There are at least 2^q/(q+1) subsets of cardinality floor(q/2). If their
integer sums were distinct, the interval [0,sum u_j] would force

    (4/3)^q < 2^16 K^17.

Since ln(4/3)>1/4 and q>K/4, this implies
K/16<16 ln2+17 ln K. At K=4096 the left side is 256 and the right
side is 220 ln2<154. The difference increases thereafter because
17/K<1/16. A collision, with the common subset elements cancelled,
proves the unrestricted-depth conclusion for K>=4096. The following
argument imposes the depth restrictions at the stated larger thresholds.

Put W_j=4^s_j u_j=3x_(previous cut)-1. Then

    W_(j+1)=2(3/4)^s_j W_j+2.

Let n_a count s_j=a and m=max(n_1,n_2). Using u_j>=5 gives
W_(j+1)/W_j<=8/5 for s=1, <=23/20 for s=2, and <=17/20 for s>=3.
If m=0 the product is below one. If q>=6m, its product is at most

    [(8/5)(23/20)(17/20)^4]^m < 1.

Indeed, before substituting q>=6m, replace n_1,n_2 by their upper bound
m in (8/5)^n1(23/20)^n2(17/20)^(q-n1-n2). Both replacements increase
the product. Closure therefore forces q<6m and m>K/24.

A complete one/two block with s rows has gain 2(3/4)^s. Only s=1,2
give positive log gain. An initial partial two-run has nonpositive gain;
a final incomplete block has gain at most 3/2. Decomposing any cyclic
interval at its one cuts yields

    H <= n_1 ln(3/2)+n_2 ln(9/8)+ln(3/2)
      <= m ln(27/16)+ln(3/2).

Since u_j<x_max/2, (1) now gives

    u_j < 2^13 K^15 (27/16)^m.                           (2)

Choose a in {1,2} with n_a=m. There are at least 2^m/(m+1) subsets
of size floor(m/2). If their integer sums are all different, the interval
from zero to sum u_j and (2) imply

    (32/27)^m < 2^15 K^17.

For x>1, ln x>2(x-1)/(x+1), by integration or differentiation. Hence
ln(32/27)>10/59>1/6. The last display and m>K/24 imply
K/144<15 ln2+17 ln K. At K=2^15 its right side is 270 ln2<189 and
its left side exceeds 227. The difference then increases, since
17/K<1/144. Two equal-cardinality subsets therefore have equal sums.
Cancel their intersection to obtain the depth-homogeneous epsilon.

For the stronger conclusion, let n_b count indices in this a-class with
following depth b. Then sum b n_b<=K. A subset's following-depth count
signature has at most product(n_b+1) possibilities. Put T=ceil(sqrt(K)).
For b<=T use n_b+1<=K+1; for b>T use n_b+1<=2^n_b and
sum_(b>T) n_b<K/(T+1)<sqrt(K). Consequently the number of signatures
is at most [2(K+1)]^T. Counting all 2^m subsets by signature and sum,
the absence of a collision would imply

    (32/27)^m < 2^14 K^16 [2(K+1)]^ceil(sqrt(K)).

This contradicts m>K/24 when K>=2^26, because

    K/144 > 14 ln2+16 ln K+2 sqrt(K) ln[2(K+1)].          (3)

At K=2^26, use ln2<7/10 and ln[2(K+1)]<ln(4K)=28 ln2.
Both sides then compare by rational arithmetic. The derivative of the
right side is at most 16/K+(ln(4K)+2)/sqrt(K), less than 1/144 at that
threshold and decreasing afterwards. The inequality ln2<7/10 follows
from the first five terms of exp(7/10)>2. The shared evidence checks
these exact rational threshold comparisons, not the imported Rhin theorem.

Cancel the common subset elements in a collision. Equal signatures give
the following-depth count equalities and also zero total count. This proves
all three conclusions. Integer spacing of sums, positivity and the full cyclic
product are essential. Native quotients divided by c have spacing 1/c,
so this is not a statement about arbitrary native words.

**Verification.** Author derivation, conditional on the stated logarithm
hypothesis. For A>=2 and A<2K, the published bound Lambda>=A^(-13.3)
implies that hypothesis. No lower period bound or independent audit is used.
