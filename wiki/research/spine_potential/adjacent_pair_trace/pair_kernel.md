---
name: research/spine_potential/adjacent_pair_trace/pair_kernel
desc: "Exact pair states, fair-prefix compression, signed boundary transfer, and counterexamples to proposed reset bounds."
tags: []
sources: []
created: 2026-10-24T12:19:46Z
updated: 2026-12-04T04:37:51Z
---

# research/spine_potential/adjacent_pair_trace/pair_kernel

***

All arguments have author standing. They supply an exact interface, not a late-time convergence estimate. The finite assertions are reproduced by the owner's evidence driver, except the figures that a passage gives as a second reader's exact counts. [[research/spine_potential/adjacent_pair_trace/quadratic_trace|The quadratic trace uses the same parity defect without a reference survival tail]].

For context, if b is the indicator of starts never reaching 1, put
V_b(X)=sum over 1<=n<X of |b(n+1)-b(n)|. The proposed summable-boundary
condition SB is sum over j>=1 of 2^(-j)V_b(2^j)<infinity. If
U_(k,H) counts adjacent pairs on [2^k,2^(k+1)) not yet certified by a
meeting or two visits to 1, then every true boundary is counted by U.
Thus LC, summability of U_(k,H(k))/2^k over k, implies SB by summing
annuli and using sum over j>=k+1 of 2^(-j)=2^(-k). An additional
positive-predecessor-density input would be needed in a density-based
composition to universal convergence; it is not proved or assumed here.
The section "From the summable boundary to convergence" below writes
that composition out.
The linked quadratic argument avoids this additional premise.

## Exact primitive state of an adjacent pair

This construction works for T_c with odd branch (3n+c)/2, c in {1,-1}.
For two trajectories let X_t,Y_t be their current values and A_t,B_t
their odd counts. Define

```text
d=A_t-B_t,
I=X_t-3^d Y_t                  if d>=0,
I=3^(-d) X_t-Y_t              if d<0.
```

Thus I is an integer and I modulo 2 is X_t-Y_t modulo 2. Put s=(d,I).
For adjacent starts s_0=(0,-1). The state (0,0) is absorbing and means
balanced fusion. A synchronous meeting with d nonzero is an additional
valid certificate, not the absorbing state of this reduced kernel.

On a simultaneous parity cylinder of length t, with the common unused
integer variable z, the two endpoints have the form

```text
X_t=3^(A_t) z+C_t,   Y_t=3^(B_t) z+D_t.
```

The carry at the wrap of the adjacent start is part of D_t. The z terms
cancel from I. Therefore (d,I) depends only on the first t input bits.
The next input bit enters both endpoint parities with odd coefficient.
For uniform residues modulo 2^k and t<k it is an independent fair bit.
In particular the law of s_k on the actual annulus [2^k,2^(k+1)) is
exactly the k-step law of the following kernel. This assertion stops at k.

Let q=X_t modulo 2. The transition F_q(d,I) is:

- If I is even, d'=d. For q=0, I'=I/2. For q=1,

```text
I'=[3I+c(3^max(-d,0)-3^max(d,0))]/2.
```

- If I is odd and d>0, then

```text
q=1: (d',I')=(d+1,(3I+c)/2),
q=0: (d',I')=(d-1,(I-c*3^(d-1))/2).
```

- If I is odd and d=0, then

```text
q=1: (d',I')=(1,(3I+c)/2),
q=0: (d',I')=(-1,(3I-c)/2).
```

- If I is odd and d<0, then

```text
q=1: (d',I')=(d+1,(I+c*3^(-d-1))/2),
q=0: (d',I')=(d-1,(3I-c)/2).
```

All divisions are exact. These formulas follow by substituting the two
actual branch maps and canceling their common slope. They do not assume
randomness or convergence. They also show that s and q suffice for the
next state even after the parity horizon. The issue there is the law of q.

The [[research/spine_potential/adjacent_pair_trace/actual_clock_repair|actual
holding-clock attempt]] replaces the fair waiting time by v_2(X-Y).
This controls equal-parity waiting but leaves the direction at mismatches
uncontrolled. L1001 shows that a stationary quadratic bounded-drift repair
cannot have a regular monotone initial endpoint budget.

Write P_c for the kernel choosing F_0 or F_1 with probabilities 1/2.
The difference d is a martingale: it holds when I is even and moves by
+1 or -1 fairly when I is odd. This is a statement about P_c, not about
the parity directions of one fixed integer after its bits are exhausted.

[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]] proves at
author tier 0 that this fair kernel absorbs from every integer state, with
survival $O_{s,\alpha}((\log H/H)^\alpha)$ for every $0<\alpha<1/2$.
The proof uses an explicit holding clock and a proper Lyapunov function.
Its conclusion concerns independent fair bits; the actual late trace still
requires the signed transfer estimate below.

## A contracting moment and a small state set at the prefix horizon

Define the signed normalized intercept

```text
u(d,I)=I/(1+3^abs(d)),       g(d,I)=sqrt(abs(u(d,I))).
```

Equivalently, with a=3^A and b=3^B,

```text
u=(b X-a Y)/(a+b).
```

For c=1 or -1 the following author bound holds at every state:

```text
P_c g <= kappa*g + 1/sqrt(2),
kappa=(sqrt(2)+sqrt(6))/4 < 1.                       (M)
```

Here is the complete argument. If both parities are even, u'=u/2.
If both are odd,

```text
u'=(3/2)u + c(b-a)/(2(a+b)),
```

whose additive term has absolute value at most 1/2. For opposite parities,
put lambda=a/(a+b). The two possible linear coefficients of u are

```text
r_1=(3/2)/(1+2lambda),
r_0=(3/2)/(3-2lambda),
```

and again each additive term has absolute value at most 1/2. The average
of their square roots is at most kappa: the sum of the two functions
(1+2lambda)^(-1/2) and (3-2lambda)^(-1/2) is convex on [0,1], symmetric
about 1/2, and hence maximized at an endpoint. At an endpoint the two
coefficients are 1/2 and 3/2. Finally
sqrt(abs(r u+h)) <= sqrt(r)*sqrt(abs(u))+sqrt(abs(h)).
This proves (M) in both parity cases. The strict inequality kappa<1 is
exact, since (sqrt(2)+sqrt(6))^2=8+4sqrt(3)<16.

Starting at s_0, g(s_0)=1/sqrt(2). Iteration gives the uniform bound

```text
E_P g(s_t) <= C_g = [1/sqrt(2)]/(1-kappa).            (M1)
```

Since the increments of d are centered and have absolute value at most
1, the exponential-moment proof of the bounded-increment inequality gives

```text
P_P(abs(d_t)>D) <= 2 exp(-D^2/(2t)).                 (M2)
```

For example, conditionally E exp(v(d_(t+1)-d_t))<=cosh(v)<=exp(v^2/2),
iterate, apply Markov, and optimize v=D/t. No imported probability
theorem is needed.

For any eta>0 choose D=floor(eta k) and M=exp(eta k). The integer states
with abs(d)<=D and abs(u)<=M number at most

```text
(2D+1) [2M(1+3^D)+1].                              (M3)
```

Outside them, (M1), Markov's inequality and (M2) bound the probability by

```text
2 exp(-D^2/(2k)) + C_g exp(-eta k/2).               (M4)
```

Consequently, for every delta>0 and all sufficiently large k there is an
explicit set K_(k,delta) of at most exp(delta k) states such that the actual
annulus's k-step state lies outside it with probability at most
C_delta exp(-c_delta k). Take eta=delta/[2(1+log 3)] and absorb the
polynomial factor in (M3). This statement concerns actual integer starts
because their prefix state law is exactly P_c^k.

This removes a state-count explosion from a possible pair-transfer
analysis. It does not show that the next endpoint parity is balanced on
these states: a small conditioning alphabet can be perfectly correlated
with one binary observable. Neither (M) nor (M4) can be iterated on the
actual late trace without its parity-defect term.

The negative sign has the same bound, as it must. For multiplier 5 the
analogous endpoint average is (sqrt(1/2)+sqrt(5/2))/2>1. More generally,
for every theta>0 Jensen gives

```text
[ (1/2)^theta + (5/2)^theta ]/2 >= (5/4)^(theta/2)>1.
```

Thus this contracting-moment proof does not transfer to 5x+1. No claim
about divergence of a particular 5x+1 orbit is made.

## Endpoint placement and the exact reset question

For a parity word w of length k and a odd steps, let r_w be its unique
residue in [0,2^k), and define the affine carry gamma_w by

```text
T_+^k(r_w+2^k z)=3^a z+c_w,
c_w=(3^a r_w+gamma_w)/2^k.
```

One has 0<=c_w<3^a. This follows inductively by exposing the next input
bit epsilon: the current c in [0,3^a) becomes (c+epsilon*3^a)/2 in an
even step, or [3(c+epsilon*3^a)+1]/2 in an odd step, with epsilon chosen
to give that branch parity. The new integer lies in the claimed range.
It also proves the parity-residue bijection, since the two choices of
epsilon give opposite branch parities. On the annulus the unused variable
is exactly z=1, so

```text
T_+^k(2^k+r_w)=3^a+c_w,
c_w=2^(-k) gamma_w modulo 3^a, with the displayed representative.
```

This is an exact integer slab and residue identity. It gives no additional
random bit. The next common bit would be fresh only if z were randomized
again, which changes the original sample. The proposed substitute is to
average the actual endpoint parity conditional on the compressed state s.

A reset **uniform over every state** is false at arbitrarily large k.
Take n=2^(k+1)-1 and n+1=2^(k+1). Their k-step data are

```text
X=2*3^k-1, Y=2, A=k, B=0, s=(k,-1).
```

Within the annulus, d=k forces these two parity words and hence this unique
start. Its endpoint parity is always odd. The conditional one-bit TV from
a fair bit is 1/2 for every k. The state's mass is only 2^(-k), so this
counterexample does not refute an averaged reset estimate.

## Exact signed comparison after the available horizon

Fix k, N=2^k, and the original uniform sample n in [N,2N). A pair is active
at time t if it has not met synchronously and the two trajectories have
not both visited 1 by time t. Let mu_t(s) be its active state mass, and
nu_t(s,q) its joint state/first-endpoint-parity mass. These are unnormalized
subprobabilities, with denominator N. Define

```text
e_t(s)=[nu_t(s,1)-nu_t(s,0)]/2,
epsilon_(k,t)=sum_s abs(e_t(s)).
```

From now on P is the fair kernel on S={(d,I): (d,I)!=(0,0)}, killed when
it reaches (0,0). Test functions are extended by zero at (0,0). Let
kappa_(t+1) be the nonnegative mass removed by the *additional* actual
certificates: a synchronous meeting at unequal odd counts, or both visits
to 1. The exact distribution identity is

```text
mu_(t+1)=mu_t P + eta_t - kappa_(t+1),
eta_t=sum_s e_t(s) [delta_(F_1(s))-delta_(F_0(s))].  (D)
```

The proof is just
nu_1=mu/2+e and nu_0=mu/2-e, followed by the actual removal. There is no
Markov assumption on the actual integer sample and no independence from
its previous history. Conditional probabilities at the present state
suffice for this one-step marginal identity.

At t=k the unfiltered state law is exactly P_c^k from s_0. Removing the
already certified pairs leaves

```text
lambda_k = delta_(s_0) P^k - mu_k >= 0.
```

Let h_l=P^l 1 on S and h_l(0,0)=0. Write a_H=h_H(s_0), the fair-kernel
survival probability. Iterating (D) gives the exact finite identity

```text
U_(k,H)/N
  = a_H - lambda_k h_(H-k)
    + sum_(t=k)^(H-1) sum_s e_t(s)
        [h_(H-1-t)(F_1(s))-h_(H-1-t)(F_0(s))]
    - sum_(t=k)^(H-1) kappa_(t+1) h_(H-1-t).        (SD)
```

Every term has a precise finite definition. In particular the last term
is absorption demonstrated on actual positive integer trajectories, not
an assumption that either one small-value visit certifies both labels.

Dropping the two nonnegative absorption terms and taking absolute values
of the middle term yields only

```text
U_(k,H)/N <= a_H + sum_(t=k)^(H-1) epsilon_(k,t).   (TV)
```

There is no extra factor 2: h is in [0,1], so its two branch values differ
by at most one. A sufficient condition would be summability in k of the
right side. The full signed alternative keeps the last term in (SD), or
constructs a comparison/corrector that bounds the signed defect against
that flux. No such estimate is proved here.

## What the fair upper tail supplies to the signed comparison

Fix $0<p<1$ and let $V_p$ be the proper potential in
[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]]. The stopped
proof is linear in $V_p(s)$: with $W_p(s)=1+V_p(s)$, a constant $K_p$
independent of $s$ satisfies

$$h_l(s)\leq K_p W_p(s)\left(\frac{\log(l+2)}{l+1}\right)^{p/2}.$$

Enlarging the constant covers small $l$. The global bound
$P V_p\leq V_p+B_p\mathbf1_{C_p}$, with $C_p$ a finite state set and
$B_p<\infty$, bounds the two branch values as well. Consequently the
branch gradient in (SD) is bounded by

$$|h_l(F_1s)-h_l(F_0s)|
 \leq\min\left(1,D_p W_p(s)
       \left(\frac{\log(l+2)}{l+1}\right)^{p/2}\right).$$

This is a proved decay estimate for the reference test function. Its
absolute substitution into (SD) introduces the weighted actual defect
$\sum_s|e_t(s)|W_p(s)$. No uniform bound on that quantity is held. Even a
hypothetical bound independent of $t$ would give, after summing the kernel,
only $O(H^{1-p/2}(\log H)^{p/2})$, which grows with $H$. The terms near the
terminal time also have no small tail factor. Thus the fair theorem does
not itself make the accumulated integer defect summable. A signed estimate
or actual absorption estimate remains necessary.

## Two failures of the attempted reset proof

**Summing the absolute comparison cannot give LC at a horizon
H(k)=O(k^2).** In the fair
kernel, the embedded nonholding d process is a simple symmetric walk,
starting with a move. Its successive nonholding directions can be exposed from a sequence of independent fair coins, even if the number of actual moves is finite. If its first H move coins avoid a return to zero,
there can be no balanced fusion by time H. For H>=1, exactly
2 binom(H-1,floor((H-1)/2)) of the 2^H words of move coins avoid a
return to zero, by the ballot count. With m=floor(H/2) this is the
fraction binom(2m,m)/4^m. Therefore

```text
a_H >= binom(2m,m)/4^m >= 1/(2 sqrt(m)),    m=floor(H/2)>=1.   (NR)
```

The second inequality holds at m=1 and passes from m to m+1, because
the ratio of successive terms is (2m+1)/(2m+2) and
(2m+1)^2>=4m(m+1). Take any horizon with k<=H(k)=O(k^2). The fair term
a_(H(k)) of (TV) is then at least a constant multiple of 1/k, so the
right side of (TV) is not summable in k even if every epsilon is zero.
This is a lower bound for that upper certificate. It is not a lower
bound for U. The absolute comparison, with its boundary flux discarded,
cannot establish LC at those horizons. [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000's upper bound]],
taken with $1/\rho<\alpha<1/2$,
makes the fair reference term summable at every fixed horizon
$H(k)=\lceil k^\rho\rceil$ with $\rho>2$. No bound on the accumulated
parity defect at such a horizon is held.

**Averaged reset error is not monotone in time.** With N=2^k, the number
2N epsilon_(k,t) is the sum, over the states of the active pairs, of the
absolute odd-minus-even count of their first endpoints. The exact finite
implementation in `evidence/util/late.py` groups actual active pairs by (d,I)
and records their odd-minus-even counts. With k=20 and c=1 it gives

| t | active pairs | 2N epsilon_(20,t) | epsilon_(20,t) |
| --- | ---: | ---: | ---: |
| 20 | 626933 | 40547 | 0.01933431625366211 |
| 40 | 575427 | 144433 | 0.06887102127075195 |
| 80 | 481788 | 384930 | 0.1835489273071289 |
| 160 | 63645 | 63307 | 0.030187129974365234 |
| 320 | 30 | 30 | 0.00001430511474609375 |

Here N=1048576. The count rises from 40547 at t=20 to 144433 at t=40.
At k=21 and c=1 it rises from 70097 at t=21 to 240764 at t=42. So the
monotonicity premise epsilon_(k,t)<=epsilon_(k,k) for all t>=k is false
at k=20 and at k=21. These are exact counts,
not a fitted rate. They do not refute exponential or summable asymptotic
bounds with a different time profile. The first-horizon joint-bit probe
also finds, for eight bits at k=20 and after
normalizing on the nonabsorbed states, the exact conditional TV
53399873/160494848 = 0.3327201693...: one good marginal bit is not a
license to supply a long independent block. The k=21 counts are a second
reader's exact recount, which also reproduces the five rows of the
table; the evidence here replays k=20 only.

The first-horizon one-bit TV has an exact sign symmetry. Pair the plus
start n with the minus start m=3N-n-1. At time k,

```text
X_minus=3^(B+1)-Y_plus,
Y_minus=3^(A+1)-X_plus.
```

The primitive state maps (d,I) to (-d,I). Its first parity maps q to
1-q+I modulo 2, a permutation depending only on that state. Removing
only (0,0), the state-averaged one-bit TV is therefore identical for the
two signs. For a direct induction, at time t<=k the reflected endpoints are
3^(B_t+1) 2^(k-t)-Y_t and 3^(A_t+1) 2^(k-t)-X_t. Before k
the subtracted multiples are even, so the two parity words are exchanged.
Substitution into the branch maps proves the formulas at t+1 and hence at k.
Thus the equality is proved, rather than inferred from sampled values. For multiple bits the shifts also
depend on A,B, so no equality is asserted with this reduced state.

The negative-control late probe at k=20,t=320 retains 461084 active pairs
and epsilon=454496/2097152. Its known distinct cycles are legitimate
survivors: the minus pair (4,5) is never certified, because 4 reaches
the fixed point 1 and 5 lies on the cycle 5,7,10. The analogous plus
calculation retaining 30 pairs proves
neither convergence of those remaining pairs nor an asymptotic rate.
An active pair need not contain a start that fails to reach 1: by a
second reader's exact count, at k=21,t=336 the plus pair starting at
2298024 is still active, and its two starts first reach 1 at times 69
and 351.
The arithmetic assertions below do not depend on these diagnostics.

**Absorption can be smaller than the signed defect.** A further
exact test evaluates the complete finite survival cone, with no state
truncation, for k=8 and H=24. On the plus map (SD) reads

```text
19/32 = 9810721/16777216 + 754911/16777216 - 295/8192.
```

The initial removal is zero. The actual survivor mass 19/32 exceeds the
fair survival mass 9810721/16777216 by 150751/16777216. Thus the
pointwise-in-(k,H) comparison U_(k,H)/2^k <= a_H is false, and the signed
error is not nonpositive. Actual boundary
absorption does not always outweigh the signed parity defect. On this
same finite cone the absolute error budget is 495/128, whereas the signed
defect is only 754911/16777216. Large cancellations are real here; their
net positive remainder has no proved scale bound. A quantitative signed
estimate is needed: neither a zero-defect nor a net-nonpositive claim
holds. The test supplies no asymptotic estimate.

For the minus control at the same k,H, the identity is

```text
39/64 = 9810721/16777216 + 412895/16777216 - 0.
```

The fair survival terms agree, while the actual signed errors and boundary
flux differ. These identities use 312485 cached (state, remaining time)
values in each full finite cone, not a truncated kernel with hidden exits.

The same holds at the next size counted. In each row below the initial
removal is zero, the four numerators have the common denominator 2^H, and
(SD) says that the actual numerator is the fair numerator plus the signed
term less the additional removal.

| (k,H) | Map | Actual | Fair | Signed term | Additional removal |
| --- | --- | ---: | ---: | ---: | ---: |
| (8,24) | plus | 9961472 | 9810721 | 754911 | 604160 |
| (8,24) | minus | 10223616 | 9810721 | 412895 | 0 |
| (10,26) | plus | 39714816 | 38861357 | 1951187 | 1097728 |
| (10,26) | minus | 38797312 | 38861357 | -64045 | 0 |

On the plus map the signed term exceeds the additional removal in both
rows, and at (10,26) the actual survivor mass exceeds the fair one by
853459/67108864. On the minus map at (10,26) the signed term is negative.
The (10,26) rows are a second reader's exact counts, made with (D)
checked state by state; the evidence here replays the (8,24) rows only.

## From the summable boundary to convergence

SB enters the attempted proof displayed in the post-mortem below only
through its last two arrows, "strong Boolean scale limit" and "C using
positive predecessor density". This section states and proves the first
and writes out the second.

**Standing.** The statement, its proof and the two compositions below
are author-recorded. A second reader judged that they stand. That reader
checked the case analysis and the bounds (S1) and (S2) exactly, for both
signs, on every annulus with j<=21; on the plus map every start below
2^23 reaches 1, so only the minus map has boundaries in that range. The
reader did not rebuild the Lean proof of L715, and read the outside
corollary used below only in the library's digest of it. This reading is
not a review under the verification rules, and it gives no tier.

**Statement.** Let s be 1 or -1, and let b be a function from the
positive integers to {0,1} with

```text
b(2m)=b(m) for m>=1,     b(2m+1)=b(3m+(3+s)/2) for m>=0.    (INV)
```

Call n a boundary when b(n) and b(n+1) differ, let V_b(X) be the number
of boundaries below X, and assume

```text
sum_(j>=1) 2^(-j) V_b(2^j) < infinity.                      (SB)
```

Then b has natural density 0 or 1: there is e in {0,1} such that
(1/X) sum_(1<=n<X) b(n) tends to e as X tends to infinity through the
positive integers. The proof uses no numbered claim of the corpus.

The indicator of the starts that never reach 1 under T satisfies (INV)
with s=1, because a start reaches 1 exactly when its image under T does.
Reaching 1 includes time zero, and 1 returns to itself by 1,2,1. For
this indicator (SB) is the condition SB of the opening of this page. The
indicator of the starts that never reach 1 under the shortcut 3x-1 map
satisfies (INV) with s=-1.

SB is a condition on the boundary alone. Let D_k be the number of
boundaries in [2^k,2^(k+1)). For every J>=1,

```text
sum_(j=1)^J 2^(-j) V_b(2^j) = sum_(k=0)^(J-1) (2^(-k)-2^(-J)) D_k.
```

So SB holds exactly when sum_(k>=0) 2^(-k) D_k is finite, that is,
exactly when the sum of 1/n over the boundaries n is finite.

**Proof for s=1.** Here (INV) reads b(2m+1)=b(3m+2). For j>=1 and
0<=u<1 put

```text
n_j(u)=floor(2^(j+u)),      g_j(u)=b(n_j(u)).
```

The values of u with n_j(u)=n form an interval of length log_2(1+1/n),
which lies between 2^(-j-1)/ln 2 and 2^(-j)/ln 2.

*The scale profiles converge.* The integer n_(j+1)(u) is 2n_j(u) or
2n_j(u)+1, and b(2n)=b(n) by (INV). So g_(j+1)(u)=g_j(u) unless
n_(j+1)(u)=2n+1 and 2n is a boundary. Each such boundary lies in
[2^(j+1),2^(j+2)) and accounts for a set of u of length at most
2^(-j-1)/ln 2. Hence, in L^1[0,1),

```text
||g_(j+1)-g_j||_1 <= 2^(-j-1) V_b(2^(j+2))/ln 2.          (S1)
```

SB makes the right side summable. The g_j therefore converge in L^1 to
a function g, which takes only the values 0 and 1 almost everywhere.
The summability is needed here: V_b(2^j)=o(2^j) alone does not give this
convergence.

*The limit is invariant under an irrational rotation.* Put
theta=log_2(3)-1, x=2^(j+u), n=floor(x) and n'=floor(3x/2). Then n' is
n_j(u+theta) when u+theta<1 and n_(j+1)(u+theta-1) otherwise. If n=2m+1,
then n' is 3m+1 or 3m+2, and b(n)=b(3m+2) by (INV). If n=2m, then n' is
3m or 3m+1, and b(n)=b(2m+1)=b(3m+2) unless n is a boundary. In both
cases b(n')=b(3m+2) unless n' or n'+1 is a boundary. So b(n)=b(n')
unless one of n, n', n'+1 is a boundary. Since n'>=2^j, the set of such
u has length at most

```text
3*2^(-j) V_b(2^(j+2))/ln 2,                               (S2)
```

which tends to zero under SB. With (S1) this gives
g(u+theta mod 1)=g(u) almost everywhere.

*Ergodicity.* The number theta is irrational, so this rotation is
ergodic for Lebesgue measure, and g is constant almost everywhere: g=0
or g=1. If g=0, the integral of g_j tends to zero. Each n in
[2^j,2^(j+1)) carries length at least 2^(-j-1)/ln 2, so

```text
#{n: b(n)=1, 2^j<=n<2^(j+1)} <= 2^(j+1) ln 2 * int g_j = o(2^j).
```

For 2^h<=X<2^(h+1) the number of n<X with b(n)=1 is at most the sum of
these counts over j<=h, plus one for n=1, which is o(X). So b has
density 0. If g=1, the same count for 1-b gives density 1.

The proof uses (INV), SB and the irrationality of log_2(3), and nothing
else.

**The case s=-1.** Here (INV) reads b(2m+1)=b(3m+1), and the same proof
applies with the boundary indices n, n', n'-1 in place of n, n', n'+1.
The odd target is then 3m+1, and the walk from n' to 3m+1 crosses only
the edges at n'-1 and n'. All three indices obey (S2). The index n'+1 is
wrong for this map. Take for b the indicator of the starts that never
reach 1 under 3x-1, j=3 and 34/3<=x<12, so that n=11 and n'=17. Both 11
and 12 reach 1. The number 17 lies on the cycle
17,25,37,55,82,41,61,91,136,68,34, and 18 and 19 reach the cycle 5,7,10.
So b(11)=0 and b(17)=1, none of 11, 17 and 18 is a boundary, and the
boundary that accounts for the mismatch is 16=n'-1, since 16 reaches 1.

SB does not follow from the structure the two maps share: for 3x-1 it
fails if the starts that reach 1 and the starts that reach the cycle
5,7,10 both have positive upper density. The first density excludes
density 1 for the starts that never reach 1, and the second excludes
density 0. The two cycles alone give neither density.

**Consequence in the corpus.** Let B be the set of starts n>=1 with
T^t(n) different from 1 for every t>=0. If SB holds for the indicator of
B, then B has natural density 0. This uses the statement above and
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 (tier 2), which gives the starts that reach 1 positive lower natural density]]:
the statement leaves density 0 or 1, and L715 excludes 1. L715 is stated
for the ordinary map. The two maps have the same starts that reach 1,
because an odd step of T is two ordinary steps and the value 3n+1 that
it skips is even and at least 4.

**Conditional on an outside theorem.** With L715, assume in addition
that B has positive lower natural density whenever it is not empty. Then
SB holds for the indicator of B if and only if every start reaches 1,
that is, for every n>=1 there is t>=0 with T^t(n)=1. Under SB the
consequence above gives B density 0, so the added premise makes B empty;
conversely, if B is empty then b is zero and V_b is zero. The added
premise is
[[../library/mazur_2026_positive_lower_density_predecessors/corollary_1_2|Corollary 1.2 of Mazur's predecessor-density note, which states that the starts that never reach 1 are none or have positive lower natural density]].
It is an outside theorem (claims checked; unrefereed). The corpus does
not hold it as a premise, and it has no tier here. So this equivalence
is conditional on it. Under it SB is not a weaker statement than
convergence.

**LC.** For every choice of integer horizons H(k)>=0, LC implies SB. A
synchronous meeting makes the two labels of a pair equal, and so do two
visits to 1, one on each orbit. So every boundary in [2^k,2^(k+1)) is an
uncertified pair, D_k<=U_(k,H) for every H>=0, and sum_k 2^(-k) D_k is
at most sum_k 2^(-k) U_(k,H(k)). LC, SB and the convergence of every
start remain unproved for T. The attempt on this page to prove LC fails.
It fails in two places, both stated under "Two failures of the attempted
reset proof". First, the absolute comparison (TV) cannot give LC: the
reset error is not monotone in time, and the fair term alone is not
summable at a horizon H(k)=O(k^2). Second, the signed comparison (SD) is
not closed by absorption, which can be smaller than the signed defect.

## Exact remaining failure and post-mortem

The attempted proof has these steps:

```text
compress the pair state at k -> reset its next parity law -> iterate
fair contraction/coalescence -> summable late certificate failures
-> strong Boolean scale limit -> C using positive predecessor density.
```

The compression is correct. It has an exact state construction and the
quantitative moment/cardinality bounds (M)--(M4): at t=k the states of
the 2^k actual pairs have exactly the k-step law of the fair kernel. A
second reader's exact count at k=22 finds the two laws identical on all
2^22 pairs, with 45943 distinct states, for each sign. Inferring a reset
from the compression is wrong. For every k>=1 the pair of starts
2^(k+1)-1 and 2^(k+1) is alone in its state (k,-1), and its next
first-endpoint parity is odd, so the odd/even counts of that state are
(1,0). Supplying an independent higher bit changes the integer sample.
The averaged one-bit version of the reset is a specific arithmetic
question. Neither the moment bound nor
[[theory/models_computation/L1001_initial_budget_downward_jumps/_index|L1001's obstruction to a stationary bounded-drift budget]]
answers it. Iteration cannot
use monotone improvement: epsilon_(k,t) rises after t=k at k=20 and at
k=21. Even with every epsilon zero, (TV) is not summable at a horizon
k<=H(k)=O(k^2), by (NR), so no small-error iteration over such a horizon
gives LC. These failures
select the signed boundary-flux version (SD) over the absolute comparison.
Its simplest repair, that boundary absorption always pays the signed
defect, fails at (k,H)=(8,24) and at (10,26) on the plus map. These facts
do not refute a useful averaged first-horizon estimate, a quantitative bound
on the remaining positive defect, or all coupling methods.

For a state s the first sum that remains to be controlled is, explicitly,

```text
sum_(N<=n<2N, s_k(n)=s) (-1)^(T^k(n)).
```

It runs over the actual pairs in that state. After k, the killed version
must also remember which pairs have actual
certificates. A prospective analytic estimate must control these signed
sums, or their pairing with the discrete gradient of h_l in (SD), on the
positive integer interval. One-orbit 3-adic Fourier decay for independent
geometric valuations does not state this two-orbit, state-conditioned,
boundary-killed estimate, and no identity is held that transfers a
one-orbit valuation estimate to this two-orbit sum.
Replacing fixed higher bits by independent ones simply sets e_t to zero
by changing the sample. Applying (M) to the late law without the e_t term
makes exactly that unsupported replacement.

The fair-kernel absorption statement is supplied by
[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]], independently
of any late integer transfer. Its holding clock is, when $d\ne0$,
$h(d,I)=v_2(I)$ if $v_2(I)<\nu(d)$ and $h(d,I)=\nu(d)+1$ otherwise, where
$\nu(d)=v_2(3^{|d|}-1)$; at $d=0$, it is $v_2(I)$ for nonzero $I$.
At odd $I$ and at $(0,0)$ the clock is zero. The clock solves $Ph-h=-1$
on even, nonabsorbing states. That equation averages the two branches
with equal weights; it does not determine how many actual pairs take
each branch. Combining it with $g$ and a concave function
of $|d|$ gives recurrence to a finite set, controlled absorption paths and
a polynomial survival upper bound. This avoids substituting an unbounded
return time into the deterministic moment estimate (M1). The missing
integer estimate remains exactly the signed correlation in (SD).

**Next pressure.** The finite Dirichlet test shows substantial signed
cancellation but refutes complete payment by the boundary flux. A further
attempt must control the positive remainder quantitatively, perhaps with
a corrector also recording the real endpoint scale. It must retain the
distinct minus-map cycles. There is no proved global estimate or specific
analytic supplier of that corrector. A larger enumeration alone would not
repair the argument, and merely naming the
remaining condition supplies no mechanism for proving it. If a finite truncation is used
to search for a corrector, its exit mass must be explicit; dropping that
mass would create a false finite-state proof.

The retained advance is the operator, its fair-prefix state compression,
and its exact interface to an actual integer trace, together with the
failed resets and the reason absorption flux must survive. It is not a
claim that the remaining distance to C is small. The target has not been
moved to proving these auxiliary results.
