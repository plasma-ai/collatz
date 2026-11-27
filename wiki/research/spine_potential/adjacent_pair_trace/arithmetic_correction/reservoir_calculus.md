---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/reservoir_calculus
desc: "Run-clock tail precision, all-discount sign certificates and an alternative local-constraint proof for logarithmic reservoirs."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T19:10:00Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/reservoir_calculus

***

This page retains supporting calculations and an alternative local-constraint
proof for the reservoir exclusions. The shorter canonical argument is
[[theory/models_computation/pair_trace/L1402_repeated_return_budget/_index|L1402's repeated-return proof]].
The distinction between a partial payment and a global supplier is developed
in [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/endpoint_payments|the endpoint-payment argument]].
All proofs on this page are author-recorded. The attached exact evidence
checks only their finite certificates and rational enclosures.

The map is T(x)=x/2 on even x and (3x+1)/2 on odd x. At an adjacent
positive start define X=T^t(n), Y=T^t(n+1), d=A_t(n)-A_t(n+1),
a(x)=v_2(x+1), L=log((X+1)(Y+1)), ell=2log 2, and Q=(d+r)^2+r^2
with r=a(X)-a(Y). The primitive state is s=(d,I), where I=X-3^dY
for d>=0 and I=3^(-d)X-Y for d<0. The adjacent state is s_0=(0,-1)
and the common-odd state is s_c=(-1,-2). Condition (S) means finite V,
V>=c*d^2-C_0 and V'-V<=C_1, with c>0 and constants independent of
the positive integer start and time. All logarithms except log_2 are natural.
The common-odd height increment is u=2log(3/2).

## Run-clock bounds and positive-anchor precision

Let l_0=a(x) for odd x and l_0=0 for even x. Let l_i, i>=1, be the lengths
of subsequent maximal odd runs. Define

    F^R_theta(x)=sum_(i>=0) theta^i l_i,
    W^R_theta(x)=sum_(i>=0) theta^i l_i^2.

Set q=log_2 3 and H_x=log_2(x+1). The height at the beginning of the i-th
run is at most H_x q^i, and l_i is at most that height. Indeed a run of
length l<=H grows height by at most l log_2(3/2); even steps decrease it.
Therefore, without C,

    F^R_theta(x)<=H_x/(1-theta q),
    W^R_theta(x)<=H_x^2/(1-theta q^2)                        (RB)

when the corresponding denominator is positive. **Every exclusion in this
section is restricted to 0<theta<q^(-2).** Values outside that range are not
covered by this tail proof. The run-return sign certificate below has a wider range.

Exact transitions are:

* odd step: F^R'=F^R-1, W^R'=W^R-2a+1;
* even to even: neither reservoir changes;
* even to odd: F^R'=F^R/theta, W^R'=W^R/theta.

The run-clock version of positive-anchor continuity needs proof; it cannot
be borrowed from the step-discounted series. Fix positive u,v. For
x_K=u+v2^K the valuations agree with those of u through floor(K/2) for
large K, since a(T^t u)<=H_u+t log_2(3/2)<K-t there. Let r_K be the number
of complete run blocks before that time. A block means its odd run followed
by the next even run. The time through r blocks is at most C_u q^r: the
odd run and following even run are each bounded by a fixed multiple of
H_u q^i, and the geometric sum gives the assertion. Applying this bound to
the first block ending after floor(K/2) proves

    r_K >= log_q K-C_u'.

At the last matching block boundary both trajectories have height O_u,v(K).
Apply (RB) there. Their remaining weighted tails differ by at most

    O(K theta^r_K)=O(K^(1+log_q theta))=o(1/K) for F^R,
    O(K^2 theta^r_K)=O(K^(2+log_q theta))=o(1) for W^R.

Thus F^R(x_K)->F^R(u) with the needed o(1/K) error, and W^R(x_K)->W^R(u).
This uses only a height upper bound, not eventual convergence of u.

For a fixed negative anchor on one of the explicitly bounded non-pole
cycles, matching extends to K-O(1) time steps and includes a positive
linear number of runs. The analogous tails are exponentially small. A
negative anchor that hits -1 instead produces an odd run of length K+O(1)
at a fixed run index, so its F^R tends to infinity at least linearly in K.
The step-discounted fixed-pole limit is not asserted for run reservoirs:
later runs can also be of order K. Only this lower bound and (RB) are
available from the preceding argument.

## An all-discount run-return sign certificate

The exact 22-step return, already held in L1401, is

    u=1817598, u'=2072698,
    T^22(n)=(3^14 n+10623730)/2^22,
    T^22(n+1)=T^22(n)+1       for n=u mod 2^22,
    mu=3^14/2^22>1.                                         (ER)

For each endpoint let c_i be the run-length difference between image and
start, padding both finite preperiods by the eventual constant run length 1.
The two finite coefficient lists are

    X: 0,-8,1,-1,1,0,-2,8,0,3,1,-8,-1,-3,-1,0,2,0,1,0,-2,0,-1,0,0
    Y: -8,0,-3,0,0,-1,0,0,0,3,0,-1,2,0,-1,-2,3,0,-3,2,2,-2,-1,
       1,3,2,-5,-3,0,0,2,0,-2,0.

Put C_i=sum_(j<=i)c_j and D_i=sum_(j<=i)C_j. For X, max D_i=0,
terminal C=-10 and terminal D=-161; for Y, max D_i=-8, terminal C=-12
and terminal D=-331. After the listed terms c_i=0, C_i remains negative,
and D_i continues to decrease. Summation by parts twice gives

    F^R(u_i')-F^R(u_i)=(1-theta)^2 sum_(i>=0) D_i theta^i<0

for **every 0<theta<1**. The lists and inequalities are recomputed exactly
in [the exact evidence](evidence/_index.md). This proves the sign for every discount; sampled values are not being
extrapolated.

## Logarithmic exponential reservoir and an alternative constraint proof

The following construction changes the size of anticipation, rather than
only its clock. Fix theta=1/8 and define

    S(x)=sum_(j>=0) theta^j 2^(a(T^j x)),  U(x)=log S(x).

For every positive x, without C,

    1/(1-theta)<=S(x)<=(x+1)/(1-3theta/2),
    S(Tx)=(S(x)-2^a(x))/theta.                              (LS)

Thus U is finite and at most logarithmic in x. Define
Q_U=(d+U_X-U_Y)^2+(U_X-U_Y)^2>=d^2/2.
It has a finite initial budget on every original finite annulus.

### The logarithm preserves the delayed-pole coefficient

At positive-anchor lifts m+v2^K, valuations match through floor(K/2).
The remaining S tail is at most O(2^K(3theta/2)^(K/2))=O((sqrt(3)/2)^K).
Consequently U(m+v2^K)->U(m), with exponentially small error; this estimate
holds for every fixed positive m, with no convergence assumption.

For a fixed negative anchor on an explicitly bounded cycle avoiding -1,
matching through K-O(1) and the same tail bound show convergence to the
finite negative-cycle series. For an anchor hitting -1 at fixed time tau,
a single term gives S>=c_tau,v 2^K and (LS) gives S<=C_v,z 2^K. Hence

    U(v2^K+z)=K log 2+O(1).                                (LP)

The coefficient of K no longer decays with tau. Through any fixed prefix
of length h whose rational anchor never equals -1, the bounded prefix in
(LS) moreover gives U_final-U_initial=-h log theta+o(1). These facts apply
uniformly over each finite set of multipliers used in an inverse prefix.
This is a concrete repair of the step- and run-discounted loss, not merely
a restatement of R.

### A state-dependent quadratic attempt is nevertheless impossible

Consider the precise family

    V=Q_U+Z^T M(s)Z+h(s).Z+G(s),  Z=(L,U_X,U_Y),             (LQ)

with arbitrary finite signed state-dependent coefficients. At theta=1/8,
no member of (LQ) satisfies (S). Here is an author proof, with the state
transport made explicit rather than assuming coefficients at s_0 and s_c
agree.

**Transport lemma.** The quadratic matrices at every primitive state on
the 22-step return (ER) must be the same. In particular M(s_0)=M(s_c),
because the first step of (ER) is even/odd and reaches s_c.

1. Lift any fixed positive base in the return cylinder by 2^R and let
   R tend to infinity. U at every prefix has a finite positive-anchor limit,
   L/R tends to ell, and Q_U is bounded. The per-step inequality at scale
   R^2 forces M_00(next)<=M_00(current). The closed state path forces equality
   at each step; call the common value beta.
2. At scale R, after that equality, the same per-step inequalities contain
   2 ell[g_next.U_next-g_current.U_current] plus bounded constants from
   height drift and h_0(next)-h_0(current). Choose the fixed positive base
   itself from a second family, as follows. Put A=3^14, M_0=2^22,
   C=10623730. For z=-8,-5,-3 and large K choose b in {1,...,A} satisfying
   M_0 2^K b=C-M_0 z mod A, and set

       m_K=[M_0(2^K b+z)-C]/A.

   This is positive and in the return cylinder, with final pair
   (2^K b+z,2^K b+z+1). All rational anchors on the finite prefix have odd
   denominator and avoid -1: hitting the fixed point -1 would prevent the
   final anchor from being z or z+1. For z=-8 just X has a future pole,
   and for z=-5 just Y does. At each prefix (LP) gives U_pole/K->log 2,
   while the other U stays bounded. Take R to infinity with m_K fixed,
   and only then K to infinity. This forces g_i(next)<=g_i(current);
   closure forces equality for each of g_X and g_Y.
3. Now use these one-pole families directly at scale K^2. The beta and g
   terms have identical leading coefficients at consecutive prefixes.
   Q_U/K^2 tends to 2(log 2)^2 at every prefix, also cancelling. The
   per-step inequality forces M_ii(next)<=M_ii(current), hence equality
   by closure. Finally z=-3 has both poles, so U_X/K,U_Y/K->log 2 and
   Q_U/K^2->0. It forces equality of M_XY in the same way.

This proof uses only a finite closed primitive-state path, but positive
integer lifts of arbitrarily large height. The two limits in item 2 are
essential. No coefficient regularity or sign condition was assumed.

**A strictly positive height coefficient is necessary.** The adjacent
negative pair (-18,-17) eventually follows, respectively, the cycle
(-7,-10,-5) of odd frequency 2/3 and the cycle
(-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34) of odd frequency 7/11.
Neither endpoint hits -1. At the positive start n=2^K-18, both initial
U values stay bounded, but its K-step discrepancy is K/33+O(1).
Consequently (S) implies beta ell^2>=c_*/1089>0 at s_0.

**Four return constraints contradict beta>0.** Write g_i=M_0i for the
common matrix, and v_*= (ell,log 2,log 2).

* The common-odd pair (2^K-1,3*2^K-1), reached from n=2^(K+1)-2, has
  Z/K->v_* and increment (u,-log 2,-log 2)+o(1). The Q_U increment is
  o(K). Its normalized drift requires v_*^T M(u,-log 2,-log 2)<=0.

* The contracting return from n=2^K-79 has both anchors -79,-78 first
  hitting -1 at time 11. It has the same profile v_* and increment
  (-v,6 log 2,6 log 2)+o(1), where v=2 log(4/3)>0. Its normalized drift
  gives the corresponding nonpositive scalar product. Six copies of
  the first constraint plus one of this one cancel both U increments.
  Since 6u-v>0, their sum gives

      2 beta+g_X+g_Y<=0.                                    (LQ1)

* At the positive-anchor expanding return, put

      a=log[S(1817598)/S(2072698)],
      b=log[S(1817599)/S(2072699)], e=2 log(mu)>0.

  Its inequality is e beta-a g_X-b g_Y<=0. In particular
  a g_X+b g_Y>=0. The exact series used here are finite preperiods plus
  the closed positive cycle, not a numerical assumption of convergence.

* At n=2^K-1199 the contracting return has final negative anchors
  (-899,-898), neither involving a pole. Put

      p=log[S(-899)/S(-1199)], q_1=log[S(-898)/S(-1198)].

  Its inequality is p g_X+q_1 g_Y<=v beta.

Exact rational series and rational logarithm enclosures prove

    3.99<a<4.01, 5.53<b<5.56,
    .006<p<.008, 1.91<q_1<1.93, .57<v<.58.

They imply q_1>p, b>a and r_1=a q_1-b p>0, as well as
2 r_1>v(b-a). Multiply the weakened expanding-return inequality by
-(q_1-p) and the last contracting inequality by b-a. Adding gives

    -r_1(g_X+g_Y)<=v(b-a) beta,
    g_X+g_Y>=-[v(b-a)/r_1] beta > -2 beta,

contradicting (LQ1). The sharper exact lower bound on
2r_1-v(b-a) computed in [the exact evidence](evidence/_index.md) is greater than 14.38.
The script encloses logarithms using the atanh series after reducing the
rational argument to [1,2), with an explicit rational tail bound.

The four inequalities, transport argument and rational enclosures above
form an alternative author proof. The exact evidence computes the
enclosures directly; no numerical optimization result is a premise.

## The raw discount-change cost

For F_theta(x)=sum theta^j a(T^j x) and
W_theta(x)=sum theta^j a(T^j x)^2, one proposed escape is theta_t increasing to 1.
The frozen resolvent is not its transition law. For theta'>theta,

    F_theta'(x)-F_theta(x)
      =sum_(j>=0)(theta'^j-theta^j)a(T^j x)>=0.              (PC)

The analogous formula for W has a squared valuation. If x has a fixed
negative anchor first hitting -1 at tau, the fixed-pole asymptotic gives a leading change of
order K for F and K^2 for W, with coefficient

    theta'^tau/(1-theta')-theta^tau/(1-theta).

Across a fixed h-step prefix before that pole, the ratio of the leading
coefficients at time t+h and time t is exactly

    theta_t^(-h) (theta_(t+h)/theta_t)^(tau-h)
                 (1-theta_t)/(1-theta_(t+h)).               (PR)

Even normalizing F by 1-theta leaves the middle factor. For an increasing
discount it can grow without bound as the pole delay grows. This is a
quantified change cost, not a no-go theorem for all time-dependent forms.

**Concrete failed transfer.** Take theta_t=(t+1)/(t+2). Apply the 22-step
expanding return to the actual positive bases 1817598 and 1817599. The
frozen theta_0=1/2 decrements are negative, but replacing the final discount
by theta_22=23/24 makes both changes positive:

| endpoint | F_(23/24)(image)-F_(1/2)(start) | parameter change at image |
| --- | ---: | ---: |
| 1817598 | 21.8055... | 29.0417... |
| 1817599 | 2.0887... | 17.2586... |

These signs are exact rational comparisons in [the exact evidence](evidence/_index.md); the
decimals only display their size. Thus using the negative frozen return
as payment after this schedule change is **false**. The monotone B_theta correction in
[[theory/models_computation/pair_trace/L1404_joint_valuation_reset/_index|L1404]]
pays its full parameter change, but fails at a different even transition.
A complete global schedule-dependent payment is not held. The exact
open link is a uniform upper bound for the full change of a finite coercive
V_t, including coefficient and discount changes, on the original positive
trajectories. The stationary exclusions do not imply its impossibility.
