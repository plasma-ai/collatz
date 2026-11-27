---
name: theory/g1_tower/L3749_dilation_weight_limits/_proof
desc: "Integer Fourier overlap counts prove flattening and its quantitative regime; a full Haar resonance proof excludes fixed widths on one actual cycle."
tags: []
sources: []
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:12:13Z
---

# theory/g1_tower/L3749_dilation_weight_limits/_proof

***

Consider balancing the spatial branch directions by growing
averages over their dilations. Fix the actual prefix length m and retain
the odd map multiplier a. Set

    W_(m,K)=1+(1/K) sum_(0<=j<K) |F_m(s,u^(a^j))|^2,
    D_m(s)=sum_(t,r<m; x_t=x_r) s^(t-r).                         (P6)

Use the same normalized outer construction and complete price, here with
V=1+|F_m(s,u^2)|^2. This explicitly uses target cut m, with no terminal
deletion or replacement by an unrelated branch.

### Exact large-width limit

**Proved at author level:** for fixed m,

    W_(m,K) -> 1+D_m(s) in L2(T^2) as K -> infinity.              (P7)

Expand |F_m|^2 into pairs (t,r). A nonzero spatial frequency is
a^j(x_t-x_r). For two fixed nonzero differences d,d', the equality
a^j d=a^k d' fixes j-k and has at most K solutions with j,k in [0,K).
Orthogonality of both circle characters gives the explicit bound

    ||W_(m,K)-(1+D_m)||_2 <= m(m-1)/sqrt(K).                     (P8)

Repeated-state terms are precisely D_m and contribute no error. For
distinct states, D_m=m. The logarithm is 1-Lipschitz on [1,infinity),
and the reciprocal weights have the same positive lower bound. Thus
integral log W tends to log(m+1) and integral V/W tends to one:

    B_m(W_(m,K)) -> log(m+1).                                   (P9)

Complete averaging returns to the energy m+1 of h=1, losing the spatial
correlations that a better correction would need.

For growing cuts put A=m(m-1)/sqrt(K) and J=A(1+m^2)/(m+1).
Equation (P8), Cauchy and 1/W<=1 give

    |integral log W-log(m+1)|<=A,
    |integral V/W-1|<=J.

If J<=1/2, then

    |B_m(W_(m,K))-log(m+1)|<=A+2J.                              (P10)

For example K_m/m^6 -> infinity makes the right side tend to zero on
any same-source nonrepeating orbit. This is an obstruction to that
averaging regime, not to every intermediate width or every source weight.

### Every fixed width retains the ordinary-cycle resonance

**Proved at author level:** every fixed K>=2 fails to give cofinally
bounded full price even for the actual ternary cycle n=1. For N=2L,

    F_N(s,u^b)=u^b(1+s u^b)D_L(s^2),  b=3^j.

Put A=3^(K-1), s=exp(i theta), u=-exp(i eta). On
pi/L<=theta<=1/4, |eta|<=theta/(4A), |sin(L theta)|>=1/2,
each |1+s u^(3^j)|<=5theta/4, while
1/(2theta)<=|D_L(s^2)|<=4/(3theta). Hence W_(N,K)<4 and the
target factor |1+s u^2|>=1. The ratio V/W is at least 1/(16theta^2)
on a strip of width theta/(2A). Integrating the middle parts of the
sine lobes gives c_K log N. Conversely W_(N,K) is at least 1/K times
the two-channel raw weight in [L3747](../L3747_normalized_outer_prices/periodic_failure.md), giving the upper bound C_K log N.

The periodic multiplier 1-s^2 gives
integral |1-s^2|^2 W_(N,K)=6. Its logarithmic mean is zero, so Jensen
gives 0<=integral log W_(N,K)<=log 6, independently of N and K.
Consequently, for every fixed K>=2,

    exp(B_N(W_(N,K))) = Theta_K(log N).                         (P11)

Adding a unit graph term compares both the target and the averaged weight
by the fixed two-vector constant kappa: in the weight, the new vector has
normalized Euclidean norm one. Odd cuts and m=N-1 therefore retain the
failure. The periodic multiplier itself still has full energy six. This
failure belongs to the fixed-width weights, not the Hardy consumer.

### Repeated states and exact frequency evaluation

For repeated states, (P7) gives the limiting price
integral_s log(1+D_m(s)): integrate V_m over u first, obtaining 1+D_m(s).
For a pure period-p orbit with distinct states and m=pL,
D_m=p|D_L(s^p)|^2. Multiplication by 1-s^p and Jensen bound this price
by log(2+2p). In particular signed period-three and quinary period-seven
controls retain their periodic corrections.

For each nonzero difference write x_t-x_r=a^v d with a not dividing d.
Group by (t-r,d), and let c_v count its multiplicities. Orthogonality
shows that the squared L2 error is the sum over these groups of

    (1/K^2) sum_(v,w)c_v c_w max(0,K-|v-w|).

The [evidence](evidence/_index.md) checks this against direct Fourier
expansion. For source 9785245695 at m=33 the squared error is 1056/K;
for source 27 at m=33 it is 1068 for K=1 and 36977/8192 for K=256.

The input is one integer graph, with its original time indices. No
ternary-specific upper gain is used in the limit theorem. The fixed-width
counterexample is specifically the actual positive ternary cycle. Neither
the limit nor that example settles intermediate growing widths under H1.
