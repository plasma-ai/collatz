---
name: theory/g1_tower/L3845_shared_clock_prices/_proof
desc: Proof, finite scope and open application of L3845.
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# theory/g1_tower/L3845_shared_clock_prices/_proof

***

All logarithms are base two. For q=3 (or q=5 where explicitly
stated), out_q(n) removes every factor of 2 and q from |n|. For nonzero
integer inputs x_i of nonzero sum z, include -z, divide by the full gcd g,
and set H=max |x_i/g| including the endpoint, W=product out_q(x_i/g)
including the endpoint, R=H/W and Phi=log R. Nondegenerate means that
the full zero relation has no nonempty proper zero subsum.

The conditional upper-bound consequences use the fixed-dimensional
arithmetic premise consumed by [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]],
at that premise's existing standing: for every fixed nondegenerate
coordinate dimension and epsilon>0, Phi<=epsilon log H+C_dimension(epsilon).
Constants are fixed before the asymptotic limit. This page does not prove
a dimension-uniform version or independently audit that premise.

### A shared binary clock: exact one-sided price

Let q be three or five, N>b>=1, r_i,d_i>=1, and let positive odd q-units
w_i,c_i satisfy q^d_i w_i+c_i=2^b. For k packets take the full row

    A_i=q^(r_i+d_i)w_i, C_i=-2^b q^r_i,
    B=2^N+sum_i c_i q^r_i,
    sum_i(A_i+C_i)+B=2^N.

Its gcd is one, since each C_i is smooth, an A_i is odd, and B is a
q-unit. Put Q=product_i w_i and s=v2(B). Both B and the negative C_i
can attain the height; A_i<|C_i|. The full ratio is exactly

    R=2^s/Q * max(1,2^b q^(max r_i)/B)
     <=2^s max(1/Q, max_i 2^b/(c_i Q))
     <=2^s max(1, max_i 2^b/(w_i c_i)).              (SC)

The last intrinsic ratios have height 2^b. For **odd k**, B is odd, so
s=0 and the held three-coordinate upper premise gives

    Phi_full^+<=epsilon b+C(epsilon).

This bound does not require sum_i b=O(N): the global clock is shared,
and a maximum, not the sum of independent gains, is bounded. For even
k, the displayed binary boundary price must be retained. If that price
is o(N) and b=O(N), the same upper implication follows.

**False without the boundary price:**

    64=9+27-24-72+124.

Here b=3, N=6, the relative phases are one, r_1=1,r_2=2, and both
intrinsic ratios are 8/5. The complete ratio is four because v2(124)=2.
The relation has no zero proper subsum. This finite counterexample does
not assert an asymptotically linear uncharged boundary valuation.

Merging all negative terms also has a price. With L=sum q^r_i, and
H,H_merge the respective primitive heights, exactly

    R_merge/R=H_merge/[H out_q(L)]<=k/out_q(L).       (SC-merge)

The full gcd remains one. A shared correction is not a free deletion of
the outside part of its sum.

### The opposed-residue repair passes its first test

The one-sided hypothesis in (SC) is material. With b=5,N=8,r=8 use

    q^r(81,9,3,-32,-32,-32),  256+3^(r+1),  q=3.

The three intrinsic subtotals are respectively 49,-23,-29, whose sum
is -3. Their individual ratios are 81/49,32/23,32/29, all below two.
The complete relation is nondegenerate and has

    R=81*3^8/(256+3^9)>26,

with odd B. Thus opposed residuals, even with odd packet count, cannot
be bounded by the one-sided intrinsic maximum. Combining the three
negative coordinates multiplies R by exactly 32/27; their sum is smooth.
After removing the common three from the internal comparison the
identity is 32=27+3+1+1. This suggests [[theory/g1_tower/L3847_balanced_digit_transport/_index|balanced digit transport]].

It does not give a cofinal exception to the held fixed-dimensional
premise: its dimension and its binary clock are fixed.

### Repeated phase classes have a paid compression

There is a stronger repair of the even-boundary issue for repeated
phases. It also restricts what the opposed construction must change as
its clock grows. Allow arbitrary positive odd q-units w_i, put
h_i=r_i+d_i, and retain A_i=q^h_i w_i, C_i=-2^b q^r_i,
B=2^N-sum(A_i+C_i), with B nonzero and r_i,h_i>=1. The residues may
have either sign. Group A_i having the same h and C_i having the same r:

    S_h=sum_(h_i=h) w_i, n_h=#{i:h_i=h}, K_r=#{i:r_i=r}.

The grouped row is (q^h S_h)_h, (-2^b q^r K_r)_r, B. Write R_g for
its full primitive ratio and H_g for its primitive height. The input
gcd is one and the grouped gcd is 2^t: it divides the endpoint 2^N,
and B is a q-unit. Its raw height Hraw_g satisfies H<=Hraw_g<=k H.
Therefore, exactly before the upper relaxations,

    R/R_g=(H/Hraw_g) 2^t
            product_h out_q(S_h) product_r out_q(K_r)
            /product_i w_i
          <= product_h n_h product_r out_q(K_r).     (PM)

Indeed 2^t divides every S_h, so it can be absorbed into one of the
factors S_h. Also S_h<=n_h product_(h_i=h)w_i for positive integers.
The height comparison is H_g<=k H. Every common divisor and coefficient
is retained in (PM); no maximum-height surrogate for a tree is used.

If the number of distinct h and r is bounded, log k=o(N), log H=O(N),
and the full relation is nondegenerate, the grouped relation has fixed
dimension, remains nondegenerate, and loses only O(log k) in Phi.
Consequently the held upper premise bounds the original Phi by o(N).
For one common r and d the loss is at most log[k out_q(k)]<=2 log k,
including even k. Thus simple replication of finitely many phase
classes does not supply the missing linear norm. Growing distinct
phases or another signed arrangement remain outside this conclusion.

The exact (SC) and (SC-merge) checks cover 6000 finite q=3,5 cases.
The separate (PM) replay covers 5000 cases, including opposed residues
and signed B. These are tests of the proved formulas, not a claim that
the sampled rows form an actual H1 chain.
