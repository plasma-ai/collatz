---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/grouping_interface
desc: The same-bank dictionary, cofinal good-terminal selection, and exact residual valuation and gcd charges left by paid phase normalization.
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T12:48:30Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/grouping_interface

This page compares the paid constructions in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/_index|complete sketch]]
with positive grouping at the same original source. All arguments are
author-recorded. Ordering the tolls removes cancellation above their
minimum normalized phase; it does not remove the full original-phase
charge, the bank's cancellation, or the outside common divisor.

## Dictionary without a bank restart

At the original anchor put M=m_0 and D_i=d_i+o_i. Write

    D=sum_(i<j)D_i,  K=sum_(i<j)k_i,
    alpha_i=sum_(h>i)D_h,  beta_i=sum_(h<i)k_h.

The anchor-chart identity is

    2^K m_j=3^D M+sum_(i<j)3^alpha_i 2^beta_i A_i.   (1)

For the exit-chart notation of the full sketch,

    B_0=3^d_0 M,  N=K,  O+d_0=D+d_j,
    p_i=alpha_i+d_j.

Dividing its entire identity by 3^d_j gives (1), with the same source.
Primitive Phi and the dyadic clock are unchanged. No new M is chosen.

Partition the original positive terms of (1), including its bank term,
into groups and denote their sums by y_G. Define

    Gamma=sum_(carry groups G)[v3(y_G)-alpha_(last G)]
       +[v3(y_bank)-alpha_b] if the bank group has carries,

where b is its last carry index; a singleton bank contributes zero.
Let C=gcd_G y_G. The surviving clock is K-v2(C), and the outside
product of primitive groups is

    product_G out(y_G/C)=product_G out(y_G)/out(C)^r, (2)

where r is the number of groups. These are compulsory exact charges.

For a normalized block I=[r,s] from
[[theory/g1_tower/L3831_paid_toll_normalization/_index|L3831]], its
contribution to this original-phase Gamma is

    q(I)-p_s >= p_r-p_s.                             (3)

The common terminal depth cancels between the charts. Thus a large
original phase span may be transferred into Gamma during normalization.
Strictly decreasing block phases imply that a sum of any nonempty set
of blocks has exactly its unique smallest block phase, by reduction
modulo three. They say nothing comparable when the original bank is
also in the group. Equation (3) is fully compatible with the paid raw
coefficient product in L3831; changing functionals must retain both.

## A source-cancellation family

For even t>=2 put M=8*3^(t-1)-1 and x_0=2M-1. Its first seven
parities are 1,0,0,1,0,1,0. Indeed the first exit is
3M-1=4(2*3^t-1), with exactly two even steps. The next odd anchor is
2*3^t-1, of depth one. Its exit has even value 3^(t+1)-1 with
2-valuation one; the following anchor has depth one since
(3^(t+1)+1)/4 is odd. Hence the two rows have

    d_0=d_1=d_2=1,  G_0=2,G_1=1,  o_0=o_1=0,
    A_0=3,A_1=1.

Their positive anchor list is (9M,9,8), with K=5. The toll phases are
strictly ordered and normalization makes no merge. Group the bank with
the first toll. The two sums are

    8*3^(t+1),  8.

They have C=8, out(C)=1, Gamma=t and surviving clock two. Their
primitive outside coefficients are both one, while the largest smooth
factor has log size (t+1)alpha. The individual toll valuation sum is
only one. The t=2 source is 45. This disproves a bound on bank Gamma
from the individual toll valuations or their order alone, when varying
finite sources. It makes no claim about an eventual fixed-source H1
chain. The evidence checks t=2,4,6,20,100 as full actual parity windows.

## A cofinal terminal selection with its correction paid

Let E_i=G_i-o_i be the complete stretch's number of even letters and
nu_i=v3(A_i). The first and last even contributions give
A_i>=3^o_i and A_i>=2^(G_i-1). Also

    A_i<3^o_i 2^E_i,
    nu_i<o_i+E_i/alpha.                              (4)

For the upper bound maintain A/3^o<2^(g-o) along the stretch. An odd
letter leaves both sides' controlling quantities unchanged. An even
letter adds 2^g/3^o<=2^(g-o) to the left and doubles the bound. The
first even contribution starts with 1<2. This proves (4) for complete
stretches, including those containing unselected odd runs.

Actual multiplication of the positive y-maps gives

    lambda_i=log(1+A_i/(3^(d_i+o_i)m_i))
            =sum_(even t in stretch)log(1+1/y_t),
    log m_(i+1)-log m_i
      =alpha d_i+(alpha-1)G_i-alpha E_i-d_(i+1)+lambda_i. (5)

On a divergent orbit eventually all y_t>=512. Since
log2(1+1/y)<2/y, eventually lambda_i<E_i/256. Late pd geometry
gives G_i<3d_(i+1)/2, hence lambda_i<3d_(i+1)/512.

Put V_i=log m_i+d_i/12. If E_i>=19d_i/20, (5) implies

    V_(i+1)-V_i
      <(alpha/20-1/12)d_i
        +[1/12-(5-3alpha)/2]d_(i+1)+lambda_i
      <-d_i/300-d_(i+1)/120.                        (6)

The rational estimates 19/12<alpha<8/5 follow from 3^12>2^19 and
3^5<2^8; the last step uses 3/512<1/120. On H1, V_i>=d_i/12 tends
to infinity. Future minima are therefore attained, and their minimizing
indices occur cofinally. At each sufficiently late such index V cannot
decrease to its successor, so the antecedent of (6) fails. At these
indices,

    E_i<19d_i/20,  D_i-nu_i>2d_i/5.                  (7)

This selection keeps the original bank in (1). It uses divergence of
one actual orbit to pay lambda_i; an arbitrary word cannot omit that
positive correction. The finite test has 150 eligible actual pd links
on seeds 7,27,6171,837799,63728127, including sixty with the antecedent
of (6). For them it checks the exact version

    m_(i+1)^600 2^(55d_(i+1)) <= m_i^600 2^(48d_i),

and checks the state minimum through the full relevant interval. The
proof, rather than the scan, supplies the universal implication.

A terminal satisfying nu_i<D_i has actual phase alpha_i+nu_i strictly
below every earlier original term, including the source. In a prefix
ending there, the normalized stack must append it as a final singleton.
It cannot merge with an earlier block: every earlier original term is
divisible by a strictly higher power of three, and so is their sum.
Conversely, any nonsingleton block ending at this terminal has actual
phase equal to that terminal phase, below its first raw phase; it cannot
satisfy L3831's first-phase invariant. Good terminal selection therefore
does not automatically produce cheap long normalized blocks. All
nineteen deep fixture terminals are good; only the second CRT terminal
passes the stated 19/20 test.

## Fixed-cut and source-copy tests

For two groups consisting of the bank alone and all carries together,
take a good last terminal and put

    u_G=(y_G/C)/out(y_G/C),  c_G=out(y_G/C),
    h_u=log max_G u_G,  h_c=log max_G c_G.

The source is odd and the first toll is odd; at a good last terminal
the all-toll sum has valuation nu_last (alpha_last=0). Its dyadic
valuation is zero, since the first toll is its unique least dyadic
term. The outside gcd with the source is at most out(M). Its size is
at least 3^(D-D_0)A_0. Therefore

    h_c >= h_u-C0,
    C0=max(0,alpha(D_0+v3(M))+log out(M)-log A_0).     (8)

To see the exact factors, the bank has ternary valuation D+v3(M),
the other group nu_last, and their common ternary valuation is nu_last.
Thus max u_G=3^(D+v3(M)-nu_last), whereas
max c_G>=3^(D-D_0-nu_last)A_0/out(M). Their ratio proves (8).
The constant is fixed only when the source and first row stay fixed.

The following declared partitions retain all original terms. The second
groups the source with the last toll and leaves the other tolls separate.
These are tests, not optimization over partitions.

| Fixture / partition | Surviving clock | Gamma | h_u | h_c |
| --- | ---: | ---: | ---: | ---: |
| Deep / bank alone, all tolls together | 9771 | 0 | 15454.969345 | 14640.298619 |
| Deep / bank plus last toll | 9771 | 0 | 14640.298619 | 25740.082102 |
| CRT / bank alone, all tolls together | 417 | 0 | 255.178963 | 853.945837 |
| CRT / bank plus last toll | 417 | 1 | 204.460163 | 1109.124800 |

The evidence evaluates the full product (2) and, for its declared
partitions, checks the exact inequality

    2^v2(C) product_G out(y_G) 3^Gamma
      >= out(M) 3^(D-sum_(i in U)D_i) product_(carry groups G)A_(first G),

where U consists of first carry indices of carry groups after the last
carry in the bank group. This finite comparison is not asserted as a
general arbitrary-partition theorem here. Both tested repairs keep the
clock on these fixtures but have large coefficients.

The source-copy construction has the sharper exact warning in
[[theory/g1_tower/L3832_sparse_source_rephasing/_index|L3832]]:
Gamma_source=A-min b_t>=A-floor(sqrt(A)), while its copy count is o(A).
This disproves a putative O(copy count) residual-valuation bound even
for one fixed ordinary B_0. All five retained terminal fixtures have
minimum copied phase zero, so their source charges are
128,256,512,1024,9752. The negative-toll and multiplier-five controls
have corresponding charges four and six in their own prime bases.

## Bounded original-source absorption

There is a paid repair for the **unsplit** source after toll
normalization. Put w=v3(M), c=out(M)=M/3^w, and P=D+w. The normalized
toll blocks with phase at least P form an initial segment. Let their
union be original rows 0,...,J-1 and put

    D_J=sum_(i<J)D_i,  K_J=sum_(i<J)k_i,
    2^K_J m_J=3^D_J M+E_J.

If the segment is empty take J=K_J=D_J=0 and m_J=M. Otherwise the
sum of its blocks is 3^(D-D_J)E_J and is divisible by 3^P. Hence

    v3(E_J)>=D_J+w,  v3(m_J)>=D_J+w,
    m_J>=3^(D_J+w).                                 (9)

The last step uses ordinary positive integrality. It is not available
for a freely chosen parity word or a 2-adic bank.

By the exact multiplicative correction in (5),

    2^K_J m_J=3^D_J M 2^lambda_J.

Every even state of a positive integer orbit has y=x+1>=3, so its
correction factor is at most 4/3. The number of such states is at most
K_J. Thus lambda_J<=(2-alpha)K_J, without any divergence assumption.
Together with (9) this proves

    (alpha-1)K_J<=log c,
    3^K_J<=2^K_J c.                                  (10)

For one fixed original source this is a uniform bound on the elapsed
clock of the high-phase region. When c=1 the region is empty.

This also pays the source's extra cancellation in every further group
of normalized blocks. It can occur only if the source group contains
the unique block of phase P and no lower-phase block. All selected
blocks then lie inside the high-phase prefix. After removing
3^(D-D_J), its positive value Z is at most 3^D_J M 2^lambda_J.
If Gamma_norm denotes excess over the minimum **normalized** phase,

    alpha Gamma_norm<=log c+lambda_J
                      <=log c/(alpha-1)<=2 log c.    (11)

The last bound uses alpha>3/2. The seed-45 family's unbounded excess
is paid by its varying outside source c; (11) does not claim a bound
uniform over those different sources. It also does not bound the
original raw Gamma or subsets of a split source.

Absorb the entire high-phase prefix into the source, retaining its
identity as an actual prefix state. Its new term is

    2^K_J 3^(D-D_J)m_J.

Every remaining block starts at dyadic exponent at least K_J. Divide
the complete equation by 2^K_J. The new source phase is
D-D_J+v3(m_J)>=P; every remaining block phase is below P. Thus the
whole positive source-and-toll list now has strictly decreasing
normalized ternary phases. Every nonempty subset has a unique least
phase, so its extra normalized ternary cancellation is zero. The
source outside cost is explicitly paid:

    out(m_J)<=m_J/3^(D_J+w)
             =c 2^(lambda_J-K_J)<=c.                 (12)

This is a bounded original-prefix absorption, rather than an arbitrary
late restart. Its only clock loss is the fixed-source bound (10).
With internal depths at least two the coefficient product is at most
c 9^m product_i A_i. Keeping the sharper constant
B_s=(1-2(2/3)^s)^(-1) replaces 9 by B_s when depths are at least s.
The two least dyadic starts, that of the new source and that of the
first remaining toll, are both zero; the subsequent toll starts
strictly increase. All block ancestry and both clocks remain attached
to the original rows.

For the primitive Phi of this fully ordered equation, direct endpoint
cancellation and the coefficient product bound give

    Phi>=delta_0 K-log c-K_J-m log 9.                (13)

Thus its H1 linear margin survives. Here the quotient's endpoint is
2^(K-K_J)m_j, its gcd is odd since its source is odd, and the
endpoint's residual ternary valuation contributes nonnegatively. These
facts justify (13) without retaining a gcd from an earlier grouping.
The fixed-dimensional arithmetic premise consequently forces the
number of remaining toll blocks to tend to infinity on a hypothetical
H1 chain. There is no conclusion about its rate from that premise.

The direct replay checks all 4970 actual pd prefixes from seeds one
through 500: 344 absorb a nonempty prefix, and 330 exceptional source
groups exercise (11). It also checks all prefixes of the two fixtures,
the four integral reversals, and the seed-45 family, where absorption
costs exactly three clock units. The control cycles retain their exact
charts. For 5x+1 a positive even chart state is at least seven, giving
correction factor at most 8/7; its corresponding cutoff check is
7^K_J<=4^K_J out_5(M). The negative-toll control has an empty
absorption; it does not import the positive source-comparison proof.

## An isolated-source span obstruction

The full phase order also gives a precise limitation on bounded positive
grouping when the source is kept separate. Write the ordered remaining
tolls as t_i=2^b_i 3^p_i C_i for 1<=i<=m, with
0=b_1<...<b_m and p_1>...>p_m. The source has dyadic valuation zero,
phase above p_1 and outside coefficient C_0. Let the endpoint be
2^N m_final, m_final odd. Partition the tolls into r nonempty groups
and retain the source as a separate coordinate.

For any toll group G, its least dyadic valuation is b_(min G), and its
least ternary valuation is p_(max G), each unique. Therefore

    out(sum_(i in G)t_i)
      =sum_(i in G)t_i / (2^b_(min G) 3^p_(max G))
      >=2^(b_(max G)-b_(min G)).                     (14)

The intervals [min G,max G] cover every consecutive gap except at most
r-1 gaps separating connected components of their union. Consequently
the sum of their b-spans is at least b_m-b_1 minus the sum of the r-1
largest consecutive b-gaps. Overlap only increases this sum.

The endpoint and the full gcd both have ternary valuation p_m, because
the lowest phase is unique in the positive list. The gcd is odd and its
outside part divides C_0, since the source remains isolated. Direct
primitive endpoint cancellation, followed by (14), gives

    Phi<= (N-b_m)+sum_(r-1 largest gaps)(b_(i+1)-b_i)
           +r log C_0.                              (15)

For a fixed r and fixed original source, this is sublinear on a clock
mesh with N-b_m=o(N) and every consecutive gap o(N). Thus positive
grouping with the source isolated cannot preserve a linear Phi margin
on that domain, even if the toll groups are nonconsecutive. H1 alone
has not been shown to imply this diffuse-clock condition. Equation (15)
does not cover a source-containing group, signed combinations, or source
splitting. In particular it does not settle the adaptive compression
problem when the new outside gcd no longer divides C_0.

## Exact open link

The unsplit, normalized representation now pays its entire source
excess with a fixed original outside price, and the bounded absorption
gives strict phase order for the full row. The raw-Gamma and split-source
counterexamples retain their scopes. The fixed-cut bound still shows
why reducing all tolls to a single coefficient need not be cheap.

The live gap is an upper estimate on these fully ordered, growing-term
actual equations, or a nondegenerate bounded-dimensional compression
preserving a linear Phi margin and log H=O(N), with the full coefficient
and common-divisor cost paid. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_accounting|sharp full-partition comparison]]
retains both outside gcds, reduces the uncovered-gap count to R-2,
and excludes positive source-last groups at every dimension. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/short_reset_interface|short-good-reset selector]]
gives whole local rows of length o(N) cofinally. It removes the
internal-mesh premise for the two-group comparison, which now needs
an exponentially large useful outside gcd. It does not force that gcd.

The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_transport/_index|paid signed terminal construction]]
solves a prescribed-gcd coefficient problem and identifies its exact
remaining actual-prefix residue input. No general adaptive estimate
is proved or refuted. The low-phase many-copy route remains separate,
with its linear source-copy charge fully retained and its binary
support/rank transport still missing.
