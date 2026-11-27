---
name: theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs/_proof
title: "Two paid original pairs from a constant block of length 2n — argument"
desc: "Exact author argument with the original-pair scope and controls."
tags: []
sources: []
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:30:00Z
---

# Two paid original pairs from a constant block of length 2n — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word profile conventions]].

Let n>=2 and choose a in {0,...,n-1}. Suppose the fixed word is constant,
with value b in {0,1}, on the interval

    [7n-a, 9n-a-1],                                  (CB)

which has length 2n. No hypothesis is imposed on the rest of the prefix
or on the rest of the local 3n-1 window. For j=a,a+1 put
c_0=0 and c_j=j-1 for j>=1, and define the supported rows

    R^j_(j+m)=(-1)^m Y^(n^2-jm+b(m-c_j)) [n,m]_Y,
                    0<=m<=n,
    R^j_k=0 otherwise.

These are actual integral polynomials. The Gaussian identity proves all
n original equations: on their support (CB) makes Phi(h)=binom(h,2)+bh;
the extra factor Y^(bm) converts the zero-bit identity into the b-bit
identity. No coefficient equation or original-prefix term has been dropped.

For b=0 these rows lie in L_0, by [[theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_index|the Gaussian profile calculation]]. For b=1 the lower-profile
allowance is

    floor((j-m)^2/4)+m-c_j >= 0.

For j>=1 this follows from x+1+floor(x^2/4)>=0 with x=m-j;
the j=0 case is immediate. The excess over the upper profile equals

    m-c_j-j(n-j)-floor((m-j)^2/4).

For j=0 it is at most one. For 1<=j<=n-1 it is at most
2-j(n-j)<=1. For j=n, x=m-n<=0 makes it at most one as well.
Thus both rows lie in L_1. Their coordinate coefficient-sum heights are
at most 2^n. In particular the powers used in the formula never introduce
negative polynomial exponents.

Their values at q are independent: the first nonzero coordinates are a
and a+1 and are nonzero monomials. They span the full point kernel on
columns a,...,a+n+1. To apply [[theory/models_computation/burst_compression/L12108_narrow_original_rectangle_rank/_index|the narrower-rectangle lemma]], put
M'=M-a and r'_k=q^(ak) r_(a+k). This is an invertible rational coordinate
change on that restricted support. It converts the equations into the
rectangle (M',n,n+1), and the complete original pair into

    (P_r(z),Q_r(z)) = t_M^a (P_(r')^(M')(z),Q_(r')^(M')(z)).

This identity uses the actual partial sums S_(M-a-k), not replacement
prefixes. The two central bits at M'-1,M' lie inside (CB) and are equal,
so the narrower lemma makes the two actual original pairs independent.
The coordinate change is only a rank proof. The price is computed from
the original integral R^j at the original M=8n.

The profile price in L9981 gives, for both rows,

    surplus >= c0*n^2+(c1-1)*n+7-log2(5)-2*log2(3),

which tends to infinity. Therefore any one fixed infinite word having
(CB), for either bit and an allowed a, at unbounded orders is excluded
from the rational source F_2(z)=u/v by the unchanged integer consumer.
Compare [[theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_index|the full constant-window construction]], which requires the whole 3n-1 window and supplies all n+1 point directions. It is still a restricted
increasing-ramp conclusion. It supplies no arbitrary-H2 or no33 extraction.

In particular, for n>=3 both edge windows from [[theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_index|the sharp edge construction]] contain (CB).
Their cheap unchanged Gaussian rows already pay two original directions.
The exact quadratic delay for their **last point direction** is real,
but the original consumer need not pay it.

The executable two-row check covers 42 cases, including arbitrary TM values
outside the prescribed finite blocks and two genuinely fixed infinite
words. For each fixed word, use TM outside the disjoint intervals
[7*2^j-1,9*2^j-1], j>=2, and fill every such interval with the same bit.
At n=4,8,16,32 this is one unchanged word in each test, with every earlier
interval retained in the full prefix. The minimum strict native-three
surpluses for bit zero are 357,1254,4679,18048; for bit one they are
371,1279,4723,18132. Every actual pair determinant is nonzero. Native-five
prices include 25^D, 5^E, and exact common removal from both original
integers; all of these quinary tests are unpaid. The same-word argument
is the proof above, not extrapolation from these eight finite tests.

## Controls and ordinary integrality

The rank and Gaussian identities also hold at the quinary odd base. The complete quinary price is negative in the retained tests and in the analogous uniform leading estimate. The six positive signed-three and quinary cycles remain unchanged. The cofinal application requires one unchanged word and its full prefixes; changing a finite center word with n does not satisfy that hypothesis. The ordinary positive-integer source is used only through [[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|the rational source bridge]] and the final fixed integer vA-uB. This result is a restricted source exclusion, not an extraction theorem for L528.
