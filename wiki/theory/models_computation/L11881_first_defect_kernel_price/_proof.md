---
name: theory/models_computation/L11881_first_defect_kernel_price/_proof
desc: "First-defect kernels are complete, but their coarse height bill is unaffordable on actual integer windows."
tags: []
sources: []
created: 2026-10-29T20:02:55Z
updated: 2026-10-29T20:02:55Z
---

# theory/models_computation/L11881_first_defect_kernel_price/_proof

***

Let c(x)=sum_(k=0)^p c_k x^k be a nonzero integer polynomial of
degree p>=1; set n=m+p, N=2m+p, m>=2. Retain all N binary digits,
with delta_i=e_(i+1)-e_i and Q_(i,j)=delta_(i+j) with 0<=i<m and 0<=j<n. Suppose

    z_i=c(E)delta_i,
    z_0=...=z_(m-2)=0,   d=z_(m-1)!=0.

All z_i through2m-2 are defined on this retained word. Put

    D=|d|,  L=sum |c_k|,
    M=(1/2) ||(x-1)c(x)||_1.

The boundary polynomial (x-1)c has coefficient sum0. Its positive
and negative masses are both M, so binarity gives |z_i|<=M and
1<=D<=M. In particular M is an integer.

Let C be the n by m matrix whose columns are c,xc,...,x^(m-1)c,
and let J consist of the first p standard coordinate vectors of Z^n.
The square matrix V=[J C] has determinant c_p^m up to sign, so is
invertible over Q. It is unimodular when c_p=+1 or-1. Define

    U=QC=(z_(i+j))_(0<=i,j<m),
    K=(det U)J-C adj(U)QJ.

Reversing the rows of U gives an upper triangular matrix with
diagonal d. Thus |det U|=D^m, and rank Q=m. The identity QK=0
is exact. In V coordinates, K has the block form

    [ (det U) I_p ; -adj(U)QJ ].

Its p columns are independent and therefore span ker Q over Q.
This is the complete family required by L11880; no saturation has
been assumed. If c_p and d are units, V and U are unimodular and
the family is in fact an integer basis. The rational-completeness
statement does not require either unit assumption.

An upper triangular m by m matrix with diagonal of magnitude D
and all strict upper entries of magnitude at most M has inverse
row sums at most D^(-1)(1+M/D)^(m-1). This follows by back
substitution: the row-sum bound at distance k from the last row is
D^(-1)(1+M/D)^k. Row reversal preserves the relevant row-sum
bound after inversion. Consequently

    max_row ||adj(U)_row||_1 <= (D+M)^(m-1).

Every entry of QJ has magnitude at most1 and every row sum of
|C| is at most L. Hence the complete family has height

    H(K) <= F := D^m + L(D+M)^(m-1).                 (FD)

This proves full-rank completion with an explicit bill, not its
payment by an actual original source. In particular it is not SST.

## The coarse bill is unaffordable

Retain one positive integer native realization of the entire word,
and put f_i=g_(i+1)-g_i, h_i=c(E)f_i. The exact recurrence is

    8h_(i+1)=9h_i+z_i.

The initial zero z_i give 8^(m-1)|h_0 and
h_(m-1)=(9/8)^(m-1)h_0. At the first defect, h_0=0 would imply

    8h_m=d.                                          (EXIT)

Thus a zero entrance cannot have a nonzero defect of magnitude
less than8 while preserving the same integer path. This applies
to signed filters as well as nonnegative ones.

For r=9/8 define B_(a,b)(g_0)=8^a/[(r^b-1)(g_0+1)+2b].
Write B=B_(m,n)(g_0) and let Bshort=B_(m-1,p+1)(g_0). Since
n=m+p>p+1,

    B < 8 Bshort.

If1<=D<=7 and m>=4, then

    F >= L 2^(m-1) >= 8 ||c||_infinity.

If F<B, the shorter filter is affordable:
||c||_infinity < B/8 < Bshort. Its actual entrance h_0 must be0
by L11873's signed bound and divisibility. Equation(EXIT) then
contradicts1<=D<=7. If D>=8, instead F>=D^m>=8^m>B. These
two cases exhaust all nonzero defects. Therefore

    F >= B_(m,m+p)(g_0) for every such actual window, m>=4. (NO-FD)

This is an exact failure of the proposed coarse pricing route.
It is stronger than an unsuccessful numerical search. There is no
large-scale affordable source class obtained by comparing(FD)
with8^m/r^n, even when D+M<8/r^(n/m). In that formal exponential
comparison, the required first-defect configurations cannot recur
on the unchanged integer source.

The theorem does NOT say H(K)>=B, nor that every saturated or
reduced basis has unaffordable height. It only rules out paying
the displayed upper estimate F. Discarding determinant content
and proving a sharper bound on the last primitive direction is
still a distinct problem.

## Evidence and controls

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/_index|The research owner states the exact finite scope, complete evidence command and native controls]]. All displayed arguments are author-recorded, with no independent tier claimed.
