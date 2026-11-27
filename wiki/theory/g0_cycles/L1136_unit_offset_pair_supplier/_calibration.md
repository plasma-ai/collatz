---
name: theory/g0_cycles/L1136_unit_offset_pair_supplier/_calibration
desc: >-
  Source-qualified one- and two-block coverage of the literal-offset certificate family, with a complete exact finite remainder.
tags: []
sources: []
created: 2026-10-24T20:05:22Z
updated: 2026-10-24T20:24:14Z
---

# theory/g0_cycles/L1136_unit_offset_pair_supplier/_calibration

***

This supporting result is author-recorded and conditional on the explicit
L328/Rhin inequality $\Lambda>\log2/(360K^{133/10})$. It proves that
$U$ exists for every positive-conductor word with at most two blocks
except powers of the trivial word $(2)$. Here $U$ means one of the
nonzero shifted expressions described on the owning claim. The analytic
bound is imported through
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]];
its source proof is not reconstructed by the finite remainder.

A block (k_i,l_i) denotes (1^(k_i-1),l_i+1), with k_i,l_i>=1. For its
starting phase s_i, put a_i=(x_(s_i)+1)/2^k_i. Then

    3^k_i a_i-1=2^l_i x_(s_(i+1)).                              (7)

The full numerator D a_i is an odd integer: the initial odd run gives
divisibility by 2^k_i and (7) makes the quotient odd. If any x_j<1,
the state gives U. If any a_i<1, H(x_(s_i)+1)=H(a_i)<=a_i<1 gives U.
Assume now every x_j and a_i is at least one.

Put epsilon=D/2^A and Lambda=A log2-K log3. The explicitly qualified
L328 estimate Lambda>log2/(360 K^(133/10)) implies

    epsilon>1/(1080 K^(133/10)).                                (8)

For Lambda<1 use 1-exp(-Lambda)>Lambda/2 and log2>2/3; for Lambda>=1
the inequality is immediate. For one block, D a=2^l-1 and a>=1 give
epsilon<2^-K. Thus 2^(10K)<1080^10 K^133. Exact comparisons at K=100
and the decreasing ratio ((K+1)/K)^133 exclude all K>=100.

For two blocks let u_i=3^k_i/2^(k_i+l_i). Solving the two affine
equations gives epsilon<2^-k0(1+u_1) and its exchanged version.
Relabel so u_1<1, since u_0u_1<1. Then

    epsilon<2 min(2^-k0,2^(-K+(log2 3)k0))
            <=2^(1-K/(1+log2 3))<2^(1-5K/13).

Together with (8), 2^(50K)<2160^130 K^1729. Exact comparisons at
K=320 and the same decreasing-ratio argument exclude K>=320.

For either m, multiplying (7) in the shifted coordinates gives

    2^A/3^K=product_i (1+(2^l_i-1)/(3^k_i a_i))<2^m.

Each added fraction is less than 1/x_(s_(i+1))<=1. With
b=bitlength(3^K), this leaves b<=A<=b+m-1. The integer filters are

    m=1: D 2^K<2^A;
    m=2: D^13 2^(5K)<2^(13(A+1)).                               (9)

They leave one one-block shape, namely the trivial word (2), and 132
oriented two-block shapes. Except for powers of (2), every shape either
has one of the small coordinates already treated, or is in the following
table up to interchange of the blocks. Index zero starts the first block.

| Blocks | U certificate | Exact H |
| --- | --- | --- |
| (1,1),(2,1) | x_0-1 | 1/5 |
| (1,1),(4,2) | x_0+8x_3-1 | 5/13 |
| (1,2),(4,1) | x_1+1 | 5/13 |
| (2,1),(3,2) | x_0+2x_3-1 | 5/13 |
| (2,2),(3,1) | x_2+1 | 11/13 |

Block interchange rotates the states, so it preserves existence of these
certificates. The driver also explicitly certifies all ten orientations.
It checks the exact tail comparisons

    2^1000>1080^10*100^133,   2^10*100^133>101^133,
    2^16000>2160^130*320^1729, 2^50*320^1729>321^1729.

This proves the one- and two-block calibration with the stated source premise. It supplies no exclusion for arbitrary block count.

## An unbounded-block calibration already covered by pairs

The explicit family of
[[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_index|L1058's positive-mass obstruction]]
has blocks $U=(2301,1346)$ and $V=(3631,2124)$ in the word
$U^{m-1}V$, $m\ge2$. Its block starts lie between 1024 and 2048,
and each block's odd run has length $k\ge2301$. The block identity
above gives $v_2(x+1)=k$, whence

$$
0<H(x+1)<2049/2^{2301}<1.
$$

Thus the literal-offset family covers this entire unbounded-m class.
It already has pair certificates, so this does not add a new integer-cycle
exclusion or supply the uniform selection gap.
