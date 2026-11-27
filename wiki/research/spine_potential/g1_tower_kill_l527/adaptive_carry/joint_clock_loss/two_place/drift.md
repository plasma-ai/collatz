---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/drift
desc: Exact two-place identities, a conditional finite-drift theorem, and complementary controls isolating the strict floor and integrality.
tags: []
sources: []
created: 2026-10-28T08:12:46Z
updated: 2026-10-28T08:12:46Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/drift

These are author-recorded arguments and finite controls, with no independent
review or tier promotion. The [entry point](evidence/_index.md) recomputes every
stated finite domain using exact integer and rational arithmetic. It does not
prove an infinite path exclusion or an unspecified theorem constant.

The path hypotheses below are precisely the arithmetic class whose exclusion
is asked for by [[theory/g1_tower/L3797_pointwise_growing_path_exclusion/_index|L3797]].
The target implication uses its consumer, not a converse.
The fixed-window input is [[../library/evertse_1984_sums_of_s_units/_index|Evertse
(1984), Theorem 2, page 228, display (14)]], specialized below.

## Exact setup and the two completions

All logarithms are binary. Write a=log_2(3), beta=a-1, rho=49/1000.
Assume the full hypothetical L3797 path:

```text
m_0=M,   2^{K_i}m_{i+1}=3^{D_i}m_i+C_i,
D_i,K_i>=h>=2,   gcd(m_i C_i,6)=1,
C_i>0,   log C_i<=(1-rho)K_i,   K_i -> infinity,
log m_j<=beta N_j+B,
N_j=sum_{i<j}K_i,   S_j=sum_{i<j}D_i,
```

Every bank and toll is an ordinary positive integer. Here M is one fixed
source and B=log M+c is fixed. Put

```text
t_i=2^{N_i}C_i/3^{S_{i+1}},
U_j=2^{N_j}m_j/3^{S_j}=M+sum_{i<j}t_i,
x_i=C_i/(2^{K_i}m_{i+1})=2^{-q_i}/m_{i+1},
q_i=K_i-log C_i>=rho K_i,
E_j=log(U_j/M)=sum_{i<j}-log(1-x_i).
```

These follow by eliminating the complete prefix, with no intermediate
bank discarded. Since 0<x_i<=2^{-rho K_i}, we have E_j=o(j),
j=o(N_j), E_j=o(N_j), and

```text
aS_j=N_j+log m_j-log M-E_j,
N_j-log M-E_j<=aS_j<=aN_j+B-log M.               (1)
```

In Q_2, U_j tends to zero: m_j is an odd integer and v_2(U_j)=N_j.
Thus the rational-term series has 2-adic sum -M. In R its terms
are positive and its partial sum is U_j-M.

If E_infinity is finite, define Lambda=lim U_j>M. Exactly,

```text
Lambda*3^{S_j}/2^{N_j}=m_j+phi_j,
phi_j=(3^{S_j}/2^{N_j})(Lambda-U_j)>0.          (2)
```

Equation (2) does not say that m_j is the floor of its left side.
That requires phi_j<1. The two limits of the series belong to different
completions; they are not one rational number to which the rational
product formula can be applied.

Standing: these identities and qualifications are proved. Neither real
drift case is excluded for the full integer class.

## Divergent drift and the limits of cheap closure

As x_i tends to zero, sum x_i diverges exactly when E_infinity is
infinite. Fix p>1 and define

```text
J_p={i>=1 : x_i >= (i+1)^{-p}}.
```

The sum over its complement is finite. Hence if E_infinity is infinite,
the sum of x_i over J_p still diverges. At each i in J_p,

```text
q_i+log m_{i+1}<=p log(i+1),
K_i<=p/rho * log(i+1),
m_{i+1}<=(i+1)^p,
aD_i<K_i+log m_{i+1}.                            (3)
```

The last inequality uses m_i>=1 and C_i>0. These particular edges have
K_i,D_i=O_p(log i) and both endpoint banks polynomially bounded in i.
No such restriction has been proved between those indices.

Close the prefix ending there to one by L3787's generalized edge:
D=h, k least with 2^k>3^h m_{i+1}, and C=2^k-3^h m_{i+1}.
Then k<log m_{i+1}+ha+1=O_{p,h}(log i), and

```text
.99k-log C>-.01k.
```

The prefix has raw weight at least .039 N_{i+1}. A fixed entry
from one to M costs a fixed amount. Therefore these closed cycles
would have mean raw weight tending to infinity, because
N_{i+1}/(i+1) tends to infinity and log i=o(i).

Failure point: no held theorem forbids these growing-length cycles.
DISPERSE controls weight left after deleting a fixed number of edges;
it is not an upper bound on total cycle mean. Cheap closure creates
no further inequality. Using L3789 would insert its open premise,
which is used here only as a repeated-cycle filter, not as a supplied upper bound.

Thus the cycle implication is proved, but the suggested contradiction
is open at a missing cycle upper bound. It does not exclude case B.
The direct repair below keeps clock growth and avoids that premise.

## The fixed-bank cycle-ladder obligation

No single repeated finite cycle tests the condition K_i tending to
infinity. A family of cycles through one fixed bank has a different scope.
Fix h>=2 and a positive integer b prime to six. Suppose there are finite
floor cycles Gamma_n based at b, with D_i,K_i>=h and minimum K_i on
Gamma_n tending to infinity. All their banks and tolls are positive units
modulo six and each toll satisfies log C_i<=(1-rho)K_i.

This assumption constructs an infinite path satisfying every L3797
hypothesis. Let beta=log_2(3)-1>0, let T_n be the total binary clock
of Gamma_n, and let

```text
H_n=max_(prefix r of Gamma_n) [log(m_r/b)-beta N_r].
```

Include the empty prefix, so H_n>=0; every H_n is finite. Set c=H_1.
Concatenate finitely many copies of Gamma_1, then finitely many copies
of Gamma_2, and so on. If L is the binary clock accumulated before a
copy of Gamma_n, its greatest source-relative envelope excess is
H_n-beta L. Before first entering Gamma_(n+1), repeat Gamma_n enough
that L>=(H_(n+1)-c)/beta. This takes finitely many copies because
T_n>0. Additional repetitions of the current cycle only decrease its
excess, so the original envelope with the single constant c holds at
every prefix of the concatenation.

Every cycle starts and ends at the same bank b: there is one ordinary
source, with no joining edge or bank replacement. Every fixed cycle
is used only finitely often, so K_i tends to infinity. All remaining
edge and floor hypotheses hold edge by edge. Thus the existence of
such a fixed-bank ladder refutes L3797 at this h.

Equivalently, L3797 at h necessarily implies that, for each fixed bank
b, the minimum edge clock among floor cycles through b is bounded.
This is a necessary cycle obligation, not the uniform mean estimate
L3789. No single repeated cycle is an L3797 counterexample. Nor is
excluding bridges between different banks enough to settle this
obligation. No existence or exclusion of these ladders is proved here.
The constructed generalized path need not be an actual divergent
shortcut orbit; refuting L3797 would not refute L527 through its
one-directional conditional consumer.

## Finite drift under logarithmic clocks and bounded local ratios

Claim: on an L3797 path, if eventually, for fixed c>0 and finite A,

```text
K_i>=c log(i+2),    D_i<=A K_i,                  (4)
```

then for every P>0 there is c_P>0 such that eventually
m_i>=c_P(i+2)^P. Consequently E_infinity is finite.

Fix a window length r before letting i tend to infinity. Set
L=N_{i+r}-N_i and T=S_{i+r}-S_i. Full elimination gives r+1 positive
integer summands, with outside-{2,3} product

```text
m_i product_{ell=i}^{i+r-1} C_ell.
```

Their maximum 2-adic norm is one, the sum has 2-adic norm 2^{-L},
and each ordinary summand is at most 2^L m_{i+r}.
Evertse 1984, Theorem 2, display (14), with S={infinity,2,3}
and place subset {2}, gives for every fixed epsilon>0

```text
rho L<=log m_i+epsilon(L+log m_{i+r})+A_{epsilon,r}. (5)
```

This is a fixed-dimensional application of the published theorem.
Positivity checks every nonempty subsum. The coordinates are ordinary
integers from one path. The source theorem is not restricted here
to primitive or S-unit coordinates. Its positive constant depends
on the fixed dimension; no rate in r is inferred.

Substitute the exact drift into (5):

```text
rho L <= (1+epsilon)log m_i+epsilon*a*T
         +epsilon*(E_{i+r}-E_i)+A_{epsilon,r}.     (6)
```

Choose epsilon>0 fixed with epsilon*a*A<=rho/2. For fixed r the drift
increment tends to zero. As T<=AL,

```text
log m_i >= rho/(2(1+epsilon))*L-O_{epsilon,r}(1)
         >= rho*c*r/(2(1+epsilon))*log(i+2)
            -O_{epsilon,r}(1).                  (7)
```

Given P, choose one finite r making this coefficient exceed P, then
let i grow. This proves the claimed bank bound. With P>1,
x_{i-1}<=1/m_i is summable, proving finite drift.

Consequence: case B is closed under (4). Case A still remains even
there. The whole arbitrary-clock case B is not closed, and no
strictly weaker keystone classification follows.

Remaining gap: clocks may grow arbitrarily slowly, or D_i/K_i
may have unbounded local spikes. The cumulative bound S_j<=N_j+O(1)
does not give D_i=O(K_i). On the slow model below, a useful window
would require r of order log i/log log i, while (5) has no priced
constant for that growing r. This is the failed step in extending (7).

## The fixed-window growth restriction

In (5) insert the original-source envelope at both endpoints. For every
fixed r and epsilon this gives

```text
(rho-a epsilon)L <= beta(1+epsilon)N_i
                   +(1+epsilon)B+A_(epsilon,r).
```

Choose epsilon=1/1000. The exact inequality 3^5<2^8 gives

```text
.0474 L <= .6006 N_i+O_(B,r)(1).
```

Since .0474*13>.6006, eventually N_(i+r)<=14N_i for each fixed r.
Call this W14. The starting index can depend on r and the source.
Iterating on the r residue classes gives
limsup (log N_j)/j<=(log 14)/r. Fix r first, let j grow, and then
let r increase: log N_j=o(j). This gives no rate for the arithmetic
constant when r grows with j.

The numerical dispersion condition used below is the necessary inequality
liminf sum_(i not in F_j) W_i/N_j>=rho for any adaptively chosen sets F_j
of fixed bounded size, where W_i=q_i+max(aD_i-K_i,0). The control models
satisfy that inequality directly; no infinite integer realization is
inferred from satisfying it.

## Complementary rational and integer controls

These explicit infinite RATIONAL-bank models are not L3797
counterexamples. They show that the known numerical restrictions
do not alone close the remainder.

For fixed h>=2 define

```text
ell_i=ceil(log_2(i+4)),
K_i=2h+ceil(log_2 ell_i),    N_j=sum_{i<j}K_i,
S_j=floor(log_3(2^{N_j}(j+1)^p)),
D_i=S_{i+1}-S_i,   C_i=1,   M=5,
m_{i+1}=(3^{D_i}m_i+1)/2^{K_i},
```

with p=0 or 2. All D_i,K_i>=h and D_i<=K_i.
Indeed K_i>=2h+1, K_i/a>h+1, and the floor increment is at least
floor(K_i/a). The extra p log_2((i+2)/(i+1)) is at most 2;
aK_i-K_i>2 for K_i>=5, giving the upper bound.

Put P_j=3^{S_j}/2^{N_j}. Then

```text
(j+1)^p/3<P_j<=(j+1)^p,
U_j=5+sum_{i<j}2^{-K_i}/P_{i+1},   m_j=P_j U_j. (8)
```

All real banks exceed one and the strict toll floor holds. The
source-relative envelope holds with c=1: since D_i<=K_i, comparison
with m_next<=(3/2)^K m+1 gives

```text
m_j<(3/2)^{N_j}(M+4/5)<2M(3/2)^{N_j}.
```

The clocks satisfy K_i=Theta_h(log log i),
N_j=Theta_h(j log log j), and bounded aD_i-K_i.
Hence W14 holds numerically and deletion of any fixed number of
W_i leaves asymptotically the whole clock, satisfying DISPERSE.
For every fixed r, the left side of (5) is O_r(log log i) whereas
log m_i is of order log i: all fixed-window numerical restrictions
are eventually satisfied.

For p=0, P_j is between 1/3 and 1. Increments in (8) have order
1/log i, so U_j and E_j diverge and m_j has order j/log j.
This is the slow-clock divergent-drift behavior that the proposed
combination W14/E2/DISPERSE was meant to exclude.

For p=2, sum 2^{-K_i}/P_{i+1} converges and m_j has order j^2.
Its scaled infinite real tail nonetheless satisfies

```text
phi_j=P_j sum_{i>=j}2^{-K_i}/P_{i+1}
      >= c_h*j/log(j+4) -> infinity,             (9)
```

by retaining j<=i<2j. Thus the numerical restrictions plus finite
drift do not supply fractional-part approximation.

Missing hypothesis: these banks are rational with powers of two
in their denominators, not ordinary integers. The 2-adic limit -M
is not asserted; the first bank is already nonintegral. This
refutes only the numerical implication, not the integer gap.

A complementary exact construction keeps integrality and both
completions, but relaxes the strict floor. Keep the same clocks and
take m_{i+1} to be the least integer prime to six strictly greater
than 3^{D_i}m_i/2^{K_i}. Put

```text
C_i=2^{K_i}m_{i+1}-3^{D_i}m_i.
```

Then all banks and tolls are positive and prime to six, with
0<C_i<6*2^{K_i}. One ordinary M=5 supplies the whole path and c=1
still works: the same envelope has additive constant at most
6*(4/9)/(1-4/9)=24/5<M.

Both completion identities now hold. For p=2, real increments are
at most 6/P_{i+1}, so the real series converges; they are at least
2^{-K_i}/P_{i+1}, so (9) still holds. For p=0 they force divergence.

The strict .951K floor is NOT provided. The exact h=2, 4096-edge
p=2 test violates it on 3057 edges, first at
(m,D,K,C)=(83,4,6,125). For p=0 it fails on 3006 edges, first at
(5,3,6,185). These are controls, not L3797 counterexamples.

Why the repair stops: the strict floor must interact with the ordinary
integer source; the numerical restrictions alone fail on the
rational model, while integrality plus both completions alone
fail on the integer rounding model. No actual-word restriction
is asserted for either generalized construction.

## Exact finite-tail denominator price

For j<k write

```text
T_{j,k}=U_k-U_j=2^{N_j}B_{j,k}/3^{S_k},
B_{j,k}=sum_{i=j}^{k-1}
          2^{N_i-N_j}3^{S_k-S_{i+1}}C_i.
```

The first term uniquely has the least binary exponent and the
last uniquely the least ternary exponent. Thus B_{j,k}>0 is prime
to six. The reduced denominator of T_{j,k} is exactly 3^{S_k}
and its binary valuation is exactly N_j. Consequently

```text
|T_{j,k}|_infinity |T_{j,k}|_2 |T_{j,k}|_3
  =B_{j,k}>=1.                                  (10)
```

Real smallness and binary divisibility are compatible: the 3-adic
denominator pays. Adding the source to get cancellation to N_k
gives exactly

```text
3^{S_k-S_j}m_j+B_{j,k}=2^{N_k-N_j}m_k.
```

This recovers the original window, with its entering bank paid.
For k-j=r fixed, Evertse gives (5); for growing r the constant is
unpriced. Replacing B_{j,k} by one coefficient needs a new upper
bound on its primitive outside part, not merely on its real value.

Standing: the finite product-formula account is proved. The
shortcut that discarded the 3-adic denominator is invalid. This
does not refute every two-place estimate.
