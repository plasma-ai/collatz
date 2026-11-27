---
name: research/models_computation/source_arithmetic_tools/logarithms/zero_rows
title: "What short zero rows and lattice duality establish"
desc: "Exact zero propagation and a recurrence-order bound delimit the useful-row method; a native rank witness rules out an unqualified unique normal."
tags: []
sources: []
created: 2026-10-29T15:28:05Z
updated: 2026-10-30T01:37:21Z
---

# What short zero rows and lattice duality establish

***

Standing: author-recorded elementary derivations and one exact finite rank
counterexample. The uniform useful integer-height supplier remains open.
The purpose is to delimit two proposed repairs of
[[theory/models_computation/L11234_recurrence_jump_source_survival/_index|L11234's surviving source direction]],
not to infer usefulness from every short homogeneous row.

## Zero position and propagation

Set p=243, q=128, R=p-q=115 and lambda=p/q. Let one native path have
integer endpoints b_0,...,b_M and signs h_0,...,h_(M-1), with

    q b_(i+1)=p b_i+R h_i,       h_i in {-1,1}.

In the positive physical chart, b_i=230t_i-17>1 and the unchanged
original is n=36t_0-5. In particular every b_i is odd. For a nonzero
integer polynomial W=sum_(j=0)^D w_j X^j of actual degree D, write

    B=sum_j |w_j|,                 psi=q^D W(lambda),
    F_s=sum_j w_j b_(s+j),         g_s=sum_j w_j h_(s+j).

An endpoint window F_s exists through s=M-D; a digit window g_s exists
through s=M-D-1. Iteration of the native identity gives

    q^D F_s = psi b_s
      +R sum_j w_j q^(D-j) sum_(t=0)^(j-1) p^(j-1-t)q^t h_(s+t).

For each j, the absolute value of its inner contribution, including R
and q^(D-j), is at most q^(D-j)(p^j-q^j)<=p^D-q^D. Therefore

    F_s=0  implies  |psi| |b_s| <= B(p^D-q^D).             (1)

By the primitive linear factor theorem, psi=0 if and only if qX-p
divides W in Z[X]. A nonzero multiple has B>=p+q=371: remove its
initial power of X; its nonzero constant coefficient has magnitude at
least p and its leading coefficient at least q. Thus B<128 guarantees
psi!=0.

Filtering the recurrence also gives

    q F_(s+1)=p F_s+R g_s.                               (2)

Since gcd(q,R)=gcd(p,R)=1, F_s=0 and |g_s|<q force
g_s=F_(s+1)=0. Conversely F_(s+1)=0 and |g_s|<p force
g_s=F_s=0. The bounds B<128 and B<243 respectively suffice.
The larger backward threshold is not a forward propagation theorem.

Suppose B<128, F_r=0 and b_r>1. The zero propagates to F_(M-D).
The native inequality b_(i+1)-1>=lambda(b_i-1), together with (1),
implies

    lambda^(M-D-r)(b_r-1) < B(p^D-q^D)/|psi|.              (3)

For D=0 no zero is possible. Otherwise a weaker useful version is

    M-r < D+log_lambda(B p^D/(b_r-1)).                    (4)

The added D pays the distance from the last window's start to its
final endpoint. In an infinite positive expanding native path, every
nonzero integer row with B<128 is consequently useful at every
position. This statement does not cover rows of height C rho^K as K
grows.

There is a distinct bound for an arbitrary B. Suppose W annihilates
K consecutive digit windows starting at s, and all corresponding
endpoints exist. Equation (2) gives q^K F_(s+K)=p^K F_s and hence
q^K divides F_s. If F_s!=0, positivity and monotonicity give

    q^K <= |F_s| <= B b_(s+D).                           (5)

If F_s=0 and psi!=0, all those endpoint values vanish and (1) gives

    lambda^K(b_s-1) < B(p^D-q^D)/|psi| <= B p^D.          (6)

A violation of (6) is a sufficient nonzero guard, but it is not
automatic at recurrence jumps. For the maximal allowed degree in
L11234, D=N-1=2J+1-K with K<=J, so D>=K+1. The crude guard comparing
K with D log_lambda(p) cannot close this range by itself. A smaller
actual degree, a larger actual |psi|, or another useful-value guard
must be supplied and priced. This failure of the deduction does not
refute a source-conditioned useful-height theorem.

There is also a sharper terminal-tail guard in
[[theory/models_computation/L11231_centered_native_filter_price/_index|L11231]]:
when F_s=0, (b_s-1)abs(W(lambda))<=B lambda^(-K).
The [[research/models_computation/source_arithmetic_tools/logarithms/bm_band|finite-tail band analysis]]
retains its complete endpoint slack and the separate affordable-row gap.
Thus (6) is a coarse degree-based estimate, not the strongest available
source-zero condition.

The residue identities used here are p=R modulo q and p=q modulo R.
The native divisibility condition modulo q is b_i+h_i=0 modulo q;
p and q are not equal modulo q.

## A complete recurrence-order consequence

Let n>=1 and let L be the minimum forward rational recurrence order
of h_0,...,h_(n-1). A recurrence of order L has a nonzero coefficient
of X^L, permits zero interior or constant coefficients, and annihilates
the n-L windows of length L+1. Thus 1<=L<=n. Put K=n-L.

There is an integer recurrence of actual degree L with

    B <= (L+1)L^(L/2).                                  (7)

To see this, let r<=L be the rank of the first L columns of the
K by (L+1) window matrix. The last column is in their span by the
definition of L. Select r independent earlier columns and r rows
giving an invertible minor. Cramer's rule supplies a recurrence with
at most r+1 nonzero coefficients. Each coefficient is an r by r
sign determinant, whose absolute value is at most r^(r/2) by
Hadamard's inequality. This proves (7). When K=0 use W=X^L.

The bound is existential for that minor construction. It does not identify
the particular output of rational Berlekamp--Massey. The different proposed
bound norm1(W)^2<=(L+1)^(L+1) for that output is refuted by
[[theory/models_computation/L11248_primitive_bm_height_bound/_index|L11248's native finite witness]],
which also retains much smaller integer rows on the same word.

If psi=0, write W=(qX-p)V and a_s=V(S)h_s for 0<=s<=K.
The recurrence equations give q a_(s+1)=p a_s. If a_0=0, all a_s
vanish; V is then a recurrence of order L-1 on the full n-letter
word, contradicting minimality. Otherwise coprimality and the reverse
triangle inequality give

    q^K <= |a_0| <= ||V||_1 <= B/(p-q),
    ||(qX-p)V||_1 >= (p-q)||V||_1.                       (8)

This handles the geometric factor without assuming its quotient is
another minimal recurrence. When psi!=0, (5) and (6) give

    K <= max(log_q(B b_L), log_lambda(B p^L/(b_0-1))),     (9)

with a strict inequality in the zero branch. The bound from (8) is
dominated by the first term in (9), since b_L>1. Also
b_L<(b_0+1)lambda^L. Using L<=n in (7) and weakening both logarithms
in (9) to base lambda therefore gives

    L >= [n-log_lambda((n+1)(b_0+1))]
         /[1+log_lambda(p)+(ln n)/(2 ln lambda)].        (10)

A negative right-hand side is vacuous. For a fixed original the
positive asymptotic lower bound has order n/log n, compatible with
L near n/2. It does not supply an affordable useful row in that
high-complexity regime.

## What the lattice dual supplies

Let K>=1, let H be the K by N matrix of consecutive sign windows,
and suppose all K+N endpoint entries needed below exist and are in
the native odd chart. Assume H has row rank K. Write
Lambda=ker(H) intersect Z^N and let u be the orthogonal projection
of (b_0,...,b_(N-1)) off the row space of H. If u!=0, then

    u/(2q^K) belongs to the dual lattice Lambda*.        (11)

Indeed a row W in Lambda has even augmentation by reducing one
annihilated sign window modulo two. Each shifted F_s is therefore
even. Equation (2) makes q^K divide F_0/2, so the pairing in (11)
is integral. Since u lies in the real span of Lambda, it is a
nonzero dual vector. By Cauchy--Schwarz, any collection of dim(Lambda)
independent lattice vectors contains a vector of Euclidean norm at
least 2q^K/||u||_2: every strictly shorter vector pairs to zero and
lies in the same proper hyperplane.

This is a conditional lower bound on a spanning collection. It is not
an upper bound on a useful integer vector, an identification of the
shortest dual vector, or a successive-minima profile. L11234 acquires
u!=0 at its stated recurrence jumps, not at every arbitrary scale.
An LLL basis gives upper bounds on the norms of those particular
basis vectors; it does not certify a shortest vector or a complete
successive-minima profile.

A proposed unique primitive normal must also pay its rank hypotheses.
For J=8, take the seventeen signs

    (-1,1,1,1,1,-1,-1,1,1,-1,-1,1,1,-1,-1,-1,-1).

They have the positive ordinary native source

    t_0=215390861940074680152580353639857683,
    n=36t_0-5=7754071029842688485492892731034876583.

An exact recipe is t_0=p^(-17)E modulo q^17, with least nonnegative
representative and E=sum_(i=0)^16 ((17-h_i)/2)p^(16-i)q^i.
Every endpoint is integral and positive. Let H have eight rows and
ten columns, H_(s,j)=h_(s+j). Rows 3 and 5 sum to zero, while the
minor with rows (0,1,2,3,4,6,7) and columns (0,1,2,3,4,8,9) has
determinant -64. Thus rank(H)=7. The row X^3+X^5 annihilates H
and has positive endpoint value b_3+b_5, so adjoining the endpoint
vector raises the rank to eight. Its joint kernel consequently has
dimension two, not one. This refutes uniqueness at arbitrary scales;
it does not contradict the guarded full-rank jump statement.

Even where the normal is unique, an exit from an endpoint-zero
stretch only gives g_J divisible by 128 through (2). No accumulating
lower norm bound across scales follows from that divisibility. The
short-row argument gives B>=128 on an infinite expanding path, hence
Euclidean norm at least 128/sqrt(N). This constant-scale bound leaves
the determinant loss J log J. Even multiplying the available forcing
factor by c^J for a fixed c>0 leaves

    J log(qc/lambda)-(J/2)log(J+2)

with finite maximum. A direct useful metric estimate or additional
cancellation of that loss remains unproved, not disproved for the
native infinite-path hypothesis.

## Controls, evidence and surviving repairs

Integrality of one fixed ordinary source is used in (2), (5), (8)
and (11). The binary alphabet supplies |g_s|<=B and the remainder
bound in (1). Positive expansion b_0>1 supplies (3) and (6).
The constant paths b=1,h=-1 and b=-1,h=1 have the zero row X-1;
they fail positive expansion. The total-floor map
t'=floor(243t/128) retains the ratio and native residue class but
has h=17-2(243t mod128) outside {-1,1}. It therefore fails the
alphabet hypothesis of these guards. The 3x-1 cycles through 5
and 17 have block ratios 9/8 and 2187/2048 and do not inhabit this
positive p=243,q=128 native chart. The 5x+1 cycles through 13 and
17 have ratio 125/128<1, so the expanding-ratio hypothesis fails.

The rank counterexample and both constant boundary paths are checked
by the `zero_rows` part of
[[research/models_computation/source_arithmetic_tools/logarithms/evidence/_index|the portable exact evidence]].
Its complete sign word and source recipe are retained in
`evidence/util/zero_rows.py`; no search output is required. The
quantified zero and recurrence arguments above are written proofs,
not consequences of a finite enumeration. There is no independent
verification or new uniform height conclusion.

The remaining construction must control a useful integer minimum at
the acquired jump horizons. A concrete alternative is to constrain
the minimization to
[[theory/models_computation/L11236_ternary_boundary_guard/_index|L11236's guaranteed useful ternary boundary class]],
retaining all degree and inverse-lift prices. The paid finite-block
constructions in
[[theory/models_computation/L11239_finite_block_source_price/_index|L11239 replace the height problem only on their acquired pattern classes]].
Native occurrence of those classes and the independent full selected
source-tuple estimate both remain open.
