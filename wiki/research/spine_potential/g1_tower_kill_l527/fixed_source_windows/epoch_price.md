---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/epoch_price
desc: |
  Exact local and grouped original norms retain outside cofactors,
  endpoints, content refunds, restart heights and block-count constants.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:27:47Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/epoch_price

Use the prefix notation of the [[_index|fixed-source sketch]]. For a
complete gap of length G_i after the initial d_i odd steps, let o_i be
the number of its odd letters. Then D_i=d_i+o_i,
k_i=G_i+d_(i+1), and

    A_i=sum_(even t in gap) 2^t 3^(odd letters after t)
       <3^o_i 2^(G_i-o_i).

The first gap letter is even, so A_i is odd. The bound follows by the
recurrences A -> 3A at an odd letter and A -> A+2^t at an even
letter, or by induction on the gap. Since o_i<G_i and
3d_(i+1)>2G_i on the positive-clearance tail,

    lambda_i:=k_i-log2 A_i > delta k_i,
    delta=1-(3/5)log2 3>0.                          (1)

The positive ternary comparison can be checked by 3^5<2^8. As
d_(i+1) tends to infinity, the number N of rows is o(K_N).

## Local and original identities

Let out(n) denote the part of a nonzero integer prime to 6. For
X+Y=Z with X,Y>0 set g=gcd(X,Y,Z), H=Z/g and

    Phi=log2 H-log2(out(X/g)out(Y/g)out(Z/g)).

For the full block [a,b),

    X=3^(P_b-P_a)u_a,
    Y=sum_(i=a)^(b-1)3^(P_b-P_(i+1))2^(K_i-K_a)A_i,
    Z=2^(K_b-K_a)u_b.

Y and g are odd. Multiplicativity of out gives the exact identity

    2^Phi out(u_a)Y
      =2^(K_b-K_a)3^(v3(Y)+v3(u_b)-v3(g))out(g)^2.   (2)

Put s_i=Gamma_(i+1)+lambda_i and let theta be the logarithm of
Y divided by its largest displayed summand. Thus 0<=theta<=log2(b-a).
Taking logarithms in (2) gives

    Phi=min_(a<=i<b)s_i-Gamma_b-log2 out(u_a)
       +alpha(v3(Y)+v3(u_b)-v3(g))+2log2 out(g)-theta. (3)

Every term is specified. In particular the carry outside cofactor has
not disappeared; it is encoded through Y and its ternary valuation.

For a partition into m consecutive groups [a_j,b_j), retain the
original source, all lifted group carries and the final endpoint:

    3^P_N u_0 + sum_j 3^(P_N-P_(b_j))2^K_(a_j)Y_j
      =2^K_N u_N.

Let g_m be the full content of these m+2 columns. Its primitive quality
is exactly

    Q_m=sum_j(min_(i in j)s_i-Gamma_(b_j))-log2 out(u_0)
       +alpha(sum_j v3(Y_j)+v3(u_N)-v3(g_m))
       +(m+1)log2 out(g_m)-sum_j theta_j.            (4)

The proof is the same cancellation of out factors as in (2). The
corresponding integer identity is

    2^Q_m out(u_0) product_j Y_j
      =2^K_N 3^(sum_j v3(Y_j)+v3(u_N)-v3(g_m))
           out(g_m)^(m+1).

At m=N this gives Phi_original>=sum_i lambda_i-log2 u_0, hence
the strict lower bound from (1). The extra ternary and content terms
are nonnegative since g_m divides every coordinate.

The core in each group is at most its last lambda. This does not give
a no-go theorem for full qualities: their primitive contents and
ternary refunds are different. The original endpoint is paid once in
(4); restarting triples use different intermediate banks and contents.

## The exact unresolved price

For primitive triples the fixed-term S-part inequality is
Phi_j<=epsilon log2 H_j+C(3,epsilon); the constant is uniform in
the triple, for each fixed epsilon>0. This is the three-coordinate
specialization of the fixed-term input used in
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]].
We use it at its retained, author-recorded standing, not as a new
quantitative theorem in the number of coordinates.

With D=Phi_original-sum_j Phi_j the complete upper price is

    D+epsilon S_height+m C(3,epsilon),
    S_height=sum_j log2 H_j.                        (5)

An actual-H1 selector that makes (5) at most
(delta-c)K_N+o(K_N), c>0, contradicts the original lower bound.
No such selector is supplied here.

The tempting sufficient condition

    min_(a<=i<b)s_i-Gamma_a-Gamma_b>=c(K_b-K_a)        (R1)

only gives Phi>=c Delta K-log2 u_0-Z_a-log2(b-a). It does not pay
height automatically. For example a complete first block from
x_0=2^472-1 has u_0=1, Delta K=10, satisfies R1 with c>1/2,
and has Phi-log2 H/64 approximately -6.6433. The initial depth is a
real cost. A sufficient repaired condition is R1 at bank-record starts,
0<c<1, together with d_a=o(Delta K) and
log(b-a)=o(Delta K). Occupation makes Z_a=o(Delta K) there: R1 and
min s-Gamma_b<=lambda_(b-1)<=Delta K imply
Gamma_a<=(1-c)Delta K, and at record banks Gamma_a is asymptotic
to log2 u_a. Then

    Phi>=(c-o(1))Delta K,
    log2 H<=(alpha+1-c+o(1))Delta K.

This would violate the fixed-triple bound for sufficiently small
epsilon. Existence of these repaired epochs on every actual H1 orbit
is open. The depth error cannot be removed by finite nonlinear prices.

## Exact corrections and first tests

The equality v3(Y)=v3(A_(b-1)) needs
v3(A_(b-1))<D_(b-1); it is not unconditional. On the complete
seed 21819 the two rows are (2,1,3),(2,63,11), with banks
5455,6137,27. Their grouped carry is 513, of ternary valuation 3,
whereas v3(63)=D_last=2. The ungrouped content is 9 and the
grouped content 27. The grouping cost is log2(57/7), approximately
3.244285. A blanket claim of forced ternary parts or no useful outside
refund would miss this fixture.

The evidence checks (2) and (4) exactly, including all 2048
partitions of the 12-row nonlinear fixture. Diagnostic optimal prices
at epsilon=1/64 omit the positive m C term and so are optimistic.
Seed 21819 and the nonlinear finite prefixes fail the old price test.
Their positive realizers change with prefix length; these computations
are not a counterexample to (5) for one infinite fixed source.

## Growing-term estimates and external force

The proposed estimate XS,

    Phi<=epsilon log2 H+C_epsilon n log2(n+1)

for every nondegenerate primitive n-term integer relation, is
**unproved here**. Fixed-term results do not supply the stated growing
constant. Since the full native height is at most
alpha(K_N+d_0)+log2 u_0, XS would bound the fast regime
limsup K_N/(N log2 N) by 2C_(delta/(2alpha))/delta.

Its external implication is substantial: apply it to the primitive
relation expressing 3^r as the sum of its binary powers. All columns
are S-units, n=s_2(3^r)+1, and Phi=log2 H=alpha r. XS would imply
s_2(3^r)>=c r/log r for some c>0. This conditional consequence is
not used as a theorem. The known affine calibration supplies no
such general growing-term estimate.

A greedy double-base decomposition with rising binary and falling
ternary valuations is still not a native counterexample: its unit
column occupies the wrong ternary corner for the original source.
The exact tested decompositions of 2^K-1 at
K=32,64,128,256,512,1024 contain 10,16,38,67,149,273 terms.
Neither their count nor an unproved native embedding settles XS.

For negative tolls the height is X rather than Z, and (2) becomes

    2^Phi out(u_b)|Y|
      =3^(P_b-P_a+v3(u_a)+v3(Y)-v3(g))out(g)^2.

The evidence retains this identity on the signed cycles. At multiplier
five, the native chart is 3x+1 and 2^d u=1 modulo 3. The positive
constant delta in (1) is unavailable there.
