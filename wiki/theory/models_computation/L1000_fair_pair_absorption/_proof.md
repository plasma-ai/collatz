---
name: theory/models_computation/L1000_fair_pair_absorption/_proof
desc: "An explicit holding clock, proper Lyapunov function, controlled accessibility, and stopped drift prove the fair absorption tail."
tags: []
sources: []
created: 2026-10-24T15:03:39Z
updated: 2026-10-24T15:03:39Z
---

# theory/models_computation/L1000_fair_pair_absorption/_proof

The kernel is the transition table on the [claim card](_index.md). All
arguments concern its independent fair branch choices. Write o=(0,0).
All logarithms without a base are natural logarithms.
The [[research/spine_potential/adjacent_pair_trace/pair_kernel|primitive-pair
research account]] derives its relation to finite integer parity prefixes.
The proof below includes the moment input and uses no convergence assumption.

## A finite holding clock

Let h(d,I) be the expected number of transitions until I first becomes odd,
with h=0 at odd I and at o. While I is even, d does not change. When d=0 and
I is nonzero, each transition divides I by two and possibly multiplies by three,
so h(0,I)=v_2(I).

For d nonzero put nu(d)=v_2(3^abs(d)-1). When s=v_2(I)<nu, each branch lowers
s by one. In the high region s>=nu (including I=0), at least one fair branch
moves to valuation nu-1: use q=0 if s=nu, and q=1 if s>nu. The other branch remains high: when s=nu its odd-branch numerator cancels
to valuation at least nu+1 before division; when s>nu the even branch still
has valuation at least nu. Thus the high phase is exactly geometric with
success probability 1/2, followed by nu-1 steps. In particular the clock is
explicit: h(d,I)=v_2(I) if v_2(I)<nu, and h(d,I)=nu+1 otherwise (I=0 uses
v_2(I)=infinity). Consequently

    0 <= h(d,I) <= nu(d)+1 <= 3+log_2(abs(d)),  d != 0.       (HC)

The equality case s=nu must not be treated as a guaranteed q=1 exit: it is the
q=0 branch which guarantees exit. The adaptive branch choice gives the exact geometric law. The elementary factorization of 3^d-1 gives nu=1
for odd d and nu=2+v_2(d) for nonzero even d.

The first-step identity, at every even-I state other than o, is

    P h - h = -1.                                           (HP)

No moment at a return time of d has been inferred from a deterministic-time
moment. h is a separately constructed hitting-time potential with the displayed
uniform bound whenever d is nonzero.

## A proper superharmonic function outside a finite set

The elementary moment inequality needed below is:

    g(d,I)=sqrt(abs(I)/(1+3^abs(d))),
    P g <= kappa g + C0,
    kappa=(sqrt(2)+sqrt(6))/4 < 31/32,  C0=1/sqrt(2)<1.        (M)

To prove it, choose integer endpoints X,Y with b X-a Y=I, where
 a=3^max(d,0), b=3^max(-d,0). Then u=(b X-a Y)/(a+b)=I/(1+3^abs(d)).
Such endpoints exist for either parity of X: one of a,b is one, and
adding (a,b) to (X,Y) preserves I and changes both parities.
For equal parities the linear coefficients of u are 1/2 and 3/2; their
additive terms have absolute value at most 1/2. For opposite parities, put
lambda=a/(a+b). The two linear coefficients are

    r_1=(3/2)/(1+2lambda),   r_0=(3/2)/(3-2lambda),

again with additive terms of absolute value at most 1/2. The sum of their
square roots is a convex symmetric function of lambda on [0,1], so its
maximum is at an endpoint and its half is kappa. Finally
sqrt(abs(r u+v))<=sqrt(r)*sqrt(abs(u))+sqrt(abs(v)). This proves (M) in
all cases, directly from the displayed transition table.

Set R=256, eps=1/1024, x=R+abs(d), and

    phi(d)=sqrt(x),   a(d)=x^(-3/2)/log(x),
    V(d,I)=phi(d)+eps a(d) [g(d,I)+2 h(d,I)].                 (V)

This is finite and nonnegative at every state. Its sublevel sets are finite:
phi bounds abs(d), and, for each such d, the positive coefficient of g bounds
abs(I).

For neighboring d the ratio of a values is at most

    M=(257/256)^3 < 2,   eta=1-M*kappa > 1/64.                (RAT)

Indeed the power contributes at most (257/256)^(3/2), and the log ratio at
most 257/256 (log x>=1); the exponent 5/2 is at most 3. The eta bound follows
from the rational check (31/32)*(257/256)^3 < 63/64.

At even I, d is fixed. By (M) and (HP), away from o,

    P V - V <= eps a(d) [-(1-kappa) g + C0-2] < 0.           (EVEN)

At odd I and abs(d)>=2, d moves by +1 or -1 fairly, and both next d values
are nonzero. Concavity of sqrt gives

    P phi - phi <= -(1/32) x^(-3/2).

For example its centered second difference is at most
-1/[8(x+1)^(3/2)], and x+1<=2x gives the claimed weaker constant. Also, by
(HC), each next h is at most 3+log_2(abs(d)+1)<=3 log x, using log 2>1/2
and log x>=log 256>3. Hence

    P V - V
      <= -(1/32)x^(-3/2)
         +eps a(d)[-eta g+M C0+6M log x]
      <= -(1/64)x^(-3/2)-eps eta a(d) g <0.                 (ODD-FAR)

The last step uses eps M(C0/log x+6)<(1/1024)*2*(1/3+6)<1/64.

For odd I and abs(d)<=1, P phi-phi<=1. A next d=0 can have unbounded h,
but only logarithmically in I: h(0,J)<=log_2(1+abs(I)) at this transition.
The other next states have h<=4. Thus the same ratio estimate gives

    P V - V <= 1+eps a(d)
      [-eta g+M(C0+8+2 log_2(1+abs(I)))].                   (ODD-NEAR)

For these three d values, abs(I)<=4g^2. The bracket tends to minus infinity
linearly in g, whereas its positive part is logarithmic. Therefore it is
negative outside a finite set. An explicit sufficient cutoff is g>=2^32:
log_2(1+abs(I))<=3+2 log_2(g), M<2, eta>1/64, and
30+8 log_2(g)<=g/128 for g>=2^32. Thus the bracket is at most -g/128.
Moreover a(d)>=1/(257*17*6)=1/26214, so eps a(d) g/128>1 at this cutoff.

It follows that P V<=V off the finite set

    C={ (d,I): abs(d)<=1, g(d,I)<2^32 },                    (SMALL)

and o belongs to C. All constants here are fixed; no empirical drift bound
or truncated transition matrix is used.

## Every state has a finite path to balanced fusion

This is a controlled path, each finite prefix having positive fair probability.
For d nonzero, make I odd by choosing q=0 repeatedly if I is nonzero. If I=0,
first choose q=1; the new I is nonzero, then choose q=0 until it is odd. Choose
the inward branch (q=0 for d>0, q=1 for d<0), decreasing abs(d) by one. Repeat
until d=0.

At d=0, an even nonzero I is halved by q=0. For odd I and c=1:

    I=1 mod 4: the word q=0,1 returns to d=0 with I'=(3I+1)/4;
    I=3 mod 4: the word q=1,0 returns to d=0 with I'=(3I-1)/4.

If abs(I)>1 these strictly decrease abs(I). The remaining values have exact
absorbing words: I=1 uses q=1,0,0; I=-1 uses q=0,0,1. Thus every state reaches
o by a finite branch word. The c=-1 kernel is conjugate by (d,I)->(d,-I),
with the same branch q, so the same conclusion holds there.

## Recurrence and absorption

For an initial state outside C, stop V at first entry into C or at V>=L.
The stopped nonnegative supermartingale bounds the probability of hitting the
upper threshold first by V(initial)/L. This follows already for each bounded
stopping horizon by conditioning one step at a time; take the horizon to
infinity using Fatou or the corresponding event bound.

A path which never enters C either has unbounded V or remains in a finite
sublevel set. The first event has probability zero as L tends to infinity.
The second also has probability zero: from each state in that finite set
there is a finite path to o in C; taking the largest length and the smallest
positive path probability gives a uniform positive chance to enter C within
that many transitions. Iteration excludes staying there forever. Therefore
C is hit almost surely from every state.

At each visit to C, the accessibility words give a uniform probability p>0
of reaching o within a fixed L0 steps. If this attempt fails, almost-sure
return to C gives another attempt. By the Markov property the probability
of failing m attempts is at most (1-p)^m. Hence o is hit almost surely.
This closes qualitative fair absorption without any stopping-time substitution
in (M).

## A polynomial survival upper bound

Let tau_o be the absorption time. Choose finite accessibility words for C, of
maximum length L0 and probability at least p>0. The value
M0=L0/p bounds the expected total occupation time of C before absorption:
start a length-L0 attempt at a visit to C, then, if it fails, wait outside C
until the next attempt. The number of attempts is dominated by a geometric
variable, and each attempt contains at most L0 visits to C. Waiting contributes
no C visits. These are ordinary stopping times of the fair chain.

Let B=max_{s in C}(P V(s)-V(s))_+, finite, and

    K_s=V(s)+B M0.

For z>=16, at every nonabsorbing state outside C with V<=z, the preceding
bounds give

    P V-V <= -c_z,   c_z=1/(2048 z^3 log z).                (LOCAL-DRIFT)

For even I this follows from a(d)>=z^(-3)/log(z^2), since
sqrt(256+abs(d))<=V<=z. For odd I with abs(d)>=2, (ODD-FAR) gives the
stronger decrement 1/(64 z^3). For the three near values outside C, the
cutoff calculation gives a decrement at least 1/8: indeed
2^32/(1024*26214*128)>9/8.

Stop at sigma=min(tau_o,tau_z), where tau_z first reaches V>=z. Conditional
drift summed up to sigma and a bounded deterministic horizon gives both

    P_s(tau_z<tau_o) <= K_s/z,
    E_s sigma <= M0+K_s/c_z.                               (STOP)

For the first, drop all negative drift and use V>=z at the upper exit.
For the second, nonnegativity of the terminal V bounds the expected number
of steps outside C by K_s/c_z; add the occupation bound M0 inside C. Pass to
unbounded stopping by monotone convergence of the counted steps. No expectation
at an unbounded return time is substituted into (M).

Consequently for every H and z>=16,

    P_s(tau_o>H)
      <= K_s/z + [M0+2048 K_s z^3 log z]/H.                 (TAIL)

Choose z=(H/log H)^(1/4), for sufficiently large H. The resulting bound is

    P_s(tau_o>H)=O_s((log H/H)^(1/4)).                      (POWER-TAIL)

The constants are finite and can be bounded from the explicit clock and
accessibility construction; their smallness is not claimed. This is a complete
upper tail, not a numerical fit or a finite-state truncation.

## Exponents arbitrarily close to one half

Fix 0<p<1. Replace phi and a by

    phi_p(d)=(R+abs(d))^p,
    a_p(d)=(R+abs(d))^(p-2)/log(R+abs(d)).

Keep V_p=phi_p+eps a_p(g+2h). For x>=R, neighboring a_p ratios are bounded
by M_R=(1+1/R)^(3-p), since the power ratio is at most
(1+1/R)^(2-p) and the logarithm ratio is at most 1+1/R. Choose R>=256
so large that eta_p=1-M_R*kappa>0. Centered second differences give, at
odd I and abs(d)>=2,

    P phi_p-phi_p <= -b_p x^(p-2),
    b_p=p(1-p)*2^(p-3)>0.

Indeed phi_p''(x)=-p(1-p)x^(p-2), and the centered average is bounded
above by -p(1-p)(x+1)^(p-2)/2. The same clock bound as before then gives

    P V_p-V_p <= -b_p x^(p-2)
      +eps a_p[-eta_p g+M_R C0+6M_R log x].

Choose eps>0 with eps M_R(C0/log R+6)<=b_p/2. The far odd-state drift
is then at most -(b_p/2)x^(p-2). At even, nonabsorbing states it is at
most -eps a_p, by (HP) and C0<1. At abs(d)<=1 the positive phi_p drift
is bounded, while the negative term -eps a_p eta_p g dominates the
logarithmic clock term. Enlarge a finite exceptional set C_p containing o
until the drift at all remaining near states is at most -1. Properness,
accessibility and the finite occupation bound are unchanged.

For all sufficiently large z and V_p<=z, the resulting local drift outside
C_p is at most

    -c'_p z^(-(2-p)/p)/log z.

Here x^p<=V_p<=z implies x<=z^(1/p), so
a_p=x^(p-2)/log x>=p z^(-(2-p)/p)/log z. The even-state bound therefore
has the displayed form. The far odd-state bound is stronger by a logarithm,
and the near-state decrement at least one suffices for large z.

The same occupation and stopping proof therefore gives

    P_s(tau_o>H) <= K_{s,p}/z
       +O_{s,p}(z^((2-p)/p) log z/H)+O_{s,p}(1/H).

Choosing z=(H/log H)^(p/2) proves

    P_s(tau_o>H)=O_{s,p}((log H/H)^(p/2)).                  (NEAR-HALF)

For the initial adjacent state, the held lower bound Omega(H^(-1/2)) is
consistent with this result. In particular E_s[tau_o^r]<infinity for every
0<r<1/2: choose p with 2r<p<1 and integrate the tail. No finite first moment
is claimed; the initial-state lower bound in fact forbids it.

For any fixed polynomial horizon H(k)=ceil(k^r) with r>2, choose
p in (2/r,1). Formula (NEAR-HALF) makes sum_k P_{(0,-1)}(tau_o>H(k)) finite.
Thus the fair reference term of the absolute comparison can be made summable
on every superquadratic polynomial horizon. Its actual accumulated parity
defect remains unbounded, and the signed comparison remains open.

## Scope and post-mortem

The contraction uses multiplier 3: kappa<1. The analogous square-root
coefficient for multiplier 5 is greater than one, so this proof supplies no
5x+1 conclusion. The entire c=-1 fair kernel is conjugate to c=1; it therefore
also absorbs almost surely under fair bits, while actual positive 3x-1 cycles
remain valid. This is precisely why fair absorption cannot replace the missing
arithmetic transfer for the late actual trace.

The holding clock h compensates the steps where d stays fixed, so a concave
function of d can pay for the normalized intercept's bounded additive cost.
The finite-set accessibility words then give absorption and a bound on total
occupation of the exceptional set. These arguments concern independent fair
bits. Signed late transfer or the actual quadratic trace still needs an
arithmetic estimate on the fixed positive integer sample.
