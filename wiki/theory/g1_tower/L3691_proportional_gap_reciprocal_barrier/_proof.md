---
name: theory/g1_tower/L3691_proportional_gap_reciprocal_barrier/_proof
desc: "Constant-numerator reverse contact has only multiplier content and a negative rate outside an explicit logarithmic-degree exception. Proof and scope."
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# theory/g1_tower/L3691_proportional_gap_reciprocal_barrier/_proof

***

All statements have author standing, tier 0. The target remains the one tape
$d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$. All other words and the full
L527 obligation remain open.

Use the scalar source coefficients and original-bank normalization in [[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688]],
without imposing its standard degree range. Here p=0, 1<=q<=m.
The exact gcd/value formulas first retain odd a>=3 and eta=+/-1; the
single-prime assertions specialize to a=3 or 5.

## Reciprocal contact and complete content

The degree range p<q is not covered by the decade reduction to p approximately
q. An elementary alternative is p=0, 1<=q<=m: the contact system is
triangular, so it avoids a large contact determinant altogether. This construction has a different contact matrix from the standard p>=q family.

Write b_k=-Phi_k/Phi_0>0 for 1<=k<=m, and let

    A_0=1,    A_j=sum_(k=1)^j b_k A_(j-k),    1<=j<=q,
    A(Z)=sum_(j=0)^q A_j Z^j,       B=Phi_0.

All A_j are positive real rationals. Strict convexity of nu_s says that in
the reciprocal coefficient the all-ones composition is the unique least
dyadic term. Thus v2(A_j)=j(nu_s(1)-nu_s(0)) and

    A(Z)=N/2^(qD(m)),       N a positive odd integer coprime to a.    (P16)

For integrality, every b_k Z^k has only a two-power denominator and its power
of a is

    F_m(k)=k(2m+21-k)/2>0       (1<=k<=m).

Hence A(Z)=1 modulo every prime dividing a, which proves the coprimality in
(P16). The tail order tau_m is EXACT here, not merely a lower bound: its
first second-source term has that order, the first-source term at the same
index is higher by m+11, and all later second-source orders strictly increase.
Since qD(m)>g_m, the A(rho-f_m) term is uniquely least. Full primitive scaling
therefore gives

    v2(Q_(m,0,q)(rho))=tau_m=alpha(m)+g_m < infinity.              (P17)

Increasing reciprocal degree does not increase this exact value.

More importantly, the full coefficient gcd is elementary in this family.
Set S_j=j(j+21)/2+10, P_m=a^S_m f_m, an integer. Then
gamma_m Phi_0=eta*2^alpha(m)/a^S_m. Clearing the complete denominator
2^(qD(m))*a^S_m produces the integer pair

    L=N*a^S_m,
    C_int=N*P_m-eta*2^(alpha(m)+qD(m)).                           (P18)

Since N is odd, gcd(N,C_int)=1. Thus the FULL coefficient gcd is

    G=gcd(a^S_m,C_int),                                        (P19)

with no prime outside a and no hidden two-content. The primitive leading
coefficient is N*a^S_m/G>=N. Positivity also gives

    N >= a^(q(m+10))*(2^g_(m-1)-1)^q.                          (P20)

This follows by retaining the A_q term and its all-ones composition.
Already (P17),(P20) rule out a cofinally useful margin when q/m>=7/20 at
a=3: the upper leading margin coefficient is at most
13/20-(7/20)(log2(3)+3/10)=-0.009736875... . This is a necessary upper
bound on this recipe's ACTUAL primitive margin, not a failed sufficient bound.

There is a stronger calculation for prime a=3 or 5. Suppose q<m, and put

    w=m-q-1,       r=v_a(2^g_w-1).

If q>r, the EXACT remaining a-denominator of C is

    v_a(C)=-S_w+r,
    primitive leading coefficient = N*a^(S_w-r).                (P21)

Proof: at the evaluated point put B_k=b_k Z^k. The finite source identity
has f_m=gamma_m Phi_0*(1-sum_(k=1)^m B_k); the final second-source constant
cancels the additive eta/2^10 in the original reverse identity. Reciprocal
contact cancels all total degrees <=q. Hence C/(gamma_m Phi_0) is the
negative sum of products of the B_k over compositions of total degree >q,
with the last part at most m and the preceding parts of total at most q.
The single part q+1 is one such term, with a-order F_m(q+1)+r.

For every other composition the sum of the F_m(part) is at least

    F_m(q+1)+min(q,m-q+9).

For total q+1 this follows from
sum F_m(parts)=F_m(q+1)+sum_(i<j) part_i part_j, whose second minimum
uses parts 1,q. For total between q+2 and m, merging parts reduces that
sum and F_m(q+2)-F_m(q+1)=m-q+9. For total above m (and at most m+q),
concavity minimizes it by parts m and the remainder; it is at least
F_m(m)+F_m(1). All the other a-orders contributed by 2^g-1 are nonnegative.
Finally r<w+10=m-q+9, since r<g_w log_a(2) and g_w<0.3w+4.3. If q>r,
the first term is uniquely least. Subtract S_m and use
S_m-F_m(q+1)=S_w to obtain (P21). Also S_w>r, so its displayed exponent
is positive. This proves the exact content statement without treating any
congruence as coordinatewise divisibility.

Combining (P20),(P21), and

    q(m+10)+S_w = m(m+19)/2+q(q+1)/2

gives the ACTUAL margin bound, uniformly in this range,

    v2(Q(rho))-log2 ||Q||_1
       <= (13/20-log2(a)/2)m^2+O_a(m).                         (P22)

The coefficient is negative at a=3 and at a=5. Thus the reciprocal repair
is refuted cofinally whenever q>r, as well as at q=m by (P20).

The exact exceptional range is still open: 1<=q<=r. At a=3, elementary
binomial lifting gives r=0 for odd g_w and r=1+v3(g_w) for even g_w.
Therefore q<=r forces q<=1+log3(g_w)=O(log m), and for q>=2 it requires
3^(q-1) to divide g_w. Fixed q remains covered by [[theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_index|the fixed-recipe barrier]]
 at its stated Subspace-Theorem scope, but growing logarithmic q is
not identified with that theorem. Formula (P19) leaves a single explicit
ternary-content question there. It is unknown here whether that content
can ever pay the full ordinary height cofinally.

This exception cannot simply be omitted: the assertion (P21) without q>r
is FALSE. At a=3,m=53,q=3 one has w=49,g_w=18,r=3,S_w=1725.
The predicted remaining exponent S_w-r would be 1722, but the exact exponent
is 1721; one additional ternary order appears. The full primitive value and
height are (2593,3085), so that genuine extra content does not produce a
positive margin in this counterexample.

`reverse_reciprocal.py` independently reconstructs the scalar sources,
reciprocal coefficients, complete pair (P18), full gcd (P19), and exact bank
value (P17). Eight ordinary cases (m,q)=(20,4),(20,8),(20,12),(20,16),
(40,8),(40,16),(40,24),(40,32) give actual margins
-117,-196,-295,-426,-428,-706,-1085,-1564. Sign control (3,-1,20,8) gives
-196 and multiplier-five control (5,1,20,8) gives -510. The first test of
the exceptional regime uses q=2,3,4 and all four phases of
g_w=2*3^(q-1). All twelve full margins are negative; the exact data include
the extra content at (53,3). Separate near-reciprocal tests p=1,2,q=12,m=20
give -338,-380 and do not refute every p<q construction.

The full gcd identity removes every off-multiplier content question in this
family. The negative-rate theorem leaves the precisely stated logarithmic-degree
ternary exception. Its tested extra cancellation does not settle the fixed tape.

The remaining prime-content question can be stated without an unspecified
ordinary norm. For a=3 let

    t=v3(N P_m-eta*2^(alpha(m)+qD(m))),
    e=S_m-min(S_m,t).

The primitive leading coefficient is exactly N*3^e. For this reciprocal
family f_m has sign -eta and |f_m|<1/2 for m>=1, by the real-source bound
in [[theory/g1_tower/L3682_proportional_gap_real_slope/_index|L3682]]; the top first-source term is at most a^-10 and A(Z)>=1.
Consequently |C/A|<1 at a=3, and the full logarithmic one-norm lies between
log2 N+e log2(3) and that number plus 1. Also log2 N=O_a(mq): each positive
composition of total j has size at most 2^(C_a m j), there are 2^(j-1)
compositions, and the explicit two-denominator in (P16) costs O(mq).
In the exceptional q=O(log m) range, a useful cofinal margin would therefore
require

    t >= (1/2-13/(20 log2(3)))m^2+o(m^2).                       [RECIP-3]

This is a necessary quadratic ternary-cancellation requirement on that same
sequence, not a premise assumed to hold. The displayed (53,3) counterexample
supplies one extra order, not such a theorem. The independent field-based
`reverse_reciprocal_scan.py` tests 444 more (a,m,q) choices: all 412 with
q>r have exactly the denominator in (P21); 32 are exceptional, and 5 of
those differ from the unjustified unconditional first-term formula. It also
replays the two near-reciprocal tests above. This confirms why the exception
must remain explicit.
