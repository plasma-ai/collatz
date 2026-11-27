---
name: research/spine_potential/adjacent_pair_trace/pair_kernel
desc: "Exact pair states, fair-prefix compression, signed boundary transfer, and counterexamples to proposed reset bounds."
tags: []
sources: []
created: 2026-10-24T12:19:46Z
updated: 2026-10-24T16:39:41Z
---

# research/spine_potential/adjacent_pair_trace/pair_kernel

***

All arguments have author standing. They supply an exact interface, not a late-time convergence estimate. The finite assertions are reproduced by the owner's evidence driver. [[research/spine_potential/adjacent_pair_trace/quadratic_trace|The quadratic trace uses the same parity defect without a reference survival tail]].

For context, if b is the indicator of starts never reaching 1, put
V_b(X)=sum over 1<=n<X of |b(n+1)-b(n)|. The proposed summable-boundary
condition SB is sum over j>=1 of 2^(-j)V_b(2^j)<infinity. If
U_(k,H) counts adjacent pairs on [2^k,2^(k+1)) not yet certified by a
meeting or two visits to 1, then every true boundary is counted by U.
Thus LC, summability of U_(k,H(k))/2^k over k, implies SB by summing
annuli and using sum over j>=k+1 of 2^(-j)=2^(-k). An additional
positive-predecessor-density input would be needed in a density-based
composition to universal convergence; it is not proved or assumed here.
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

**The linear-horizon absolute comparison cannot certify SB.** In the fair
kernel, the embedded nonholding d process is a simple symmetric walk,
starting with a move. Its successive nonholding directions can be exposed from a sequence of independent fair coins, even if the number of actual moves is finite. If its first H move coins avoid a return to zero,
there can be no balanced fusion by time H. Therefore

```text
a_H >= binom(2 floor(H/2),floor(H/2))/4^floor(H/2)
     = Omega(H^(-1/2)).                            (NR)
```

The probability is the elementary symmetric-walk no-return count: reflection or the ballot identity gives the displayed central binomial ratio.
For H(k)<=Ck the right side of (TV) is nonsummable even if every epsilon
were zero. More generally H(k)=O(k^2) also leaves a nonsummable lower
bound for this upper-certificate expression. This does not lower-bound U.
It proves that this particular absolute comparison, with its boundary
flux discarded, cannot establish LC at those time scales. [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000's upper bound]]
makes the fair reference term summable at every fixed horizon
$H(k)=\lceil k^\rho\rceil$ with $\rho>2$. No accumulated parity-defect
bound on that horizon is proved.

**Averaged reset error is not monotone in time.** The exact finite
implementation in `evidence/util/late.py` groups actual active pairs by (d,I)
and records their odd-minus-even counts. With k=20 and c=1 it gives

| t | active pairs | 2N epsilon_(20,t) | epsilon_(20,t) |
| --- | ---: | ---: | ---: |
| 20 | 626933 | 40547 | 0.01933431625366211 |
| 40 | 575427 | 144433 | 0.06887102127075195 |
| 80 | 481788 | 384930 | 0.1835489273071289 |
| 160 | 63645 | 63307 | 0.030187129974365234 |
| 320 | 30 | 30 | 0.00001430511474609375 |

Here N=1048576. Thus the concrete monotonicity premise
 epsilon_(k,t)<=epsilon_(k,k) for all t>=k is false. These are exact counts,
not a fitted rate. They do not refute exponential or summable asymptotic
bounds with a different time profile. The first-horizon joint-bit probe
also finds conditional TV 0.3327201693 for eight bits at k=20, after
normalizing on the nonabsorbed states: one good marginal bit is not a
license to supply a long independent block.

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
survivors. The analogous plus calculation retaining 30 pairs proves
neither convergence of those remaining pairs nor an asymptotic rate.
The arithmetic assertions below do not depend on these diagnostics.

**The signed error cannot simply be declared nonpositive.** A further
exact test evaluates the complete finite survival cone, with no state
truncation, for k=8 and H=24. On the plus map (SD) reads

```text
19/32 = 9810721/16777216 + 754911/16777216 - 295/8192.
```

The initial removal is zero. The actual survivor mass 19/32 exceeds the
fair survival mass 9810721/16777216 by 150751/16777216. Thus the proposed
pointwise-in-(k,H) comparison U_(k,H)/2^k <= a_H is false. Actual boundary
absorption does not always outweigh the signed parity defect. On this
same finite cone the absolute error budget is 495/128, whereas the signed
defect is only 754911/16777216. Large cancellations are real here; their
net positive remainder has no proved scale bound. This test selects a
quantitative signed estimate over either a zero-defect or a net-nonpositive
claim. It supplies no asymptotic estimate.

For the minus control at the same k,H, the identity is

```text
39/64 = 9810721/16777216 + 412895/16777216 - 0.
```

The fair survival terms agree, while the actual signed errors and boundary
flux differ. These identities use 312485 cached (state, remaining time)
values in each full finite cone, not a truncated kernel with hidden exits.

## Exact remaining failure and post-mortem

The attempted proof was:

```text
compress the pair state at k -> reset its next parity law -> iterate
fair contraction/coalescence -> summable late certificate failures
-> strong Boolean scale limit -> C using positive predecessor density.
```

The first arrow now has an exact state construction and the quantitative
moment/cardinality bounds (M)--(M4). The next arrow cannot mean pointwise
reset, by the singleton family. Its averaged one-bit version is a specific
arithmetic question, not supplied by the moment bound. Iteration cannot
use monotone improvement, by the exact table. Even a successful small-error
linear-time iteration would not make (TV) summable, by (NR). These failures
select the signed boundary-flux version (SD) over that absolute reset proof.
Its simplest repair, assuming that the signed defect is always paid by
boundary absorption, also fails at the exact k=8,H=24 comparison. They do
not refute a useful averaged first-horizon estimate, a quantitative bound
on the remaining positive defect, or all coupling methods.

For a state s the first missing correlation is, explicitly,

```text
sum_(N<=n<2N, s_k(n)=s) (-1)^(T^k(n)).
```

After k, the killed version must also remember which pairs have actual
certificates. A prospective analytic estimate must control these signed
sums, or their pairing with the discrete gradient of h_l in (SD), on the
positive integer interval. One-orbit 3-adic Fourier decay for independent
geometric valuations does not state this two-orbit, state-conditioned,
boundary-killed estimate. No interface from the Tao line to it is proved.
Replacing fixed higher bits by independent ones simply sets e_t to zero
by changing the sample. Applying (M) to the late law without the e_t term
makes exactly that unsupported replacement.

The fair-kernel absorption statement is supplied by
[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]], independently
of any late integer transfer. Its holding clock is
$h(d,I)=\min(v_2(I),\nu(d)+1)$ when $d\ne0$, except that valuation
$\nu(d)$ also takes the value $\nu(d)+1$, where
$\nu(d)=v_2(3^{|d|}-1)$; at $d=0$, it is $v_2(I)$ for nonzero $I$.
At odd $I$ and at $(0,0)$ the clock is zero. The clock solves $Ph-h=-1$
on even, nonabsorbing states. Combining it with $g$ and a concave function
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
