---
name: theory/models_computation/pair_trace/L9194_posterior_credit_obstruction/_proof
desc: "Complete argument and scope for L9194."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9194_posterior_credit_obstruction/_proof

***

For the positive odd map S(x)=(3x+1)/2^a, a=v_2(3x+1), write
x_i=S^i(y), A_i=sum_(j<i)a_j, c_i=3^i/2^A_i, L_i=x_i/c_i,
w_i=L_i^(-2), and tau for the first hit of 1. The inverse operator is
(P_a f)(x)=(3/2^a)^2 f((2^a x-1)/3) when its predecessor is a
positive odd integer, and zero otherwise; P=sum_(a>=1)P_a.
All sums over sources or endpoints below are over positive odd integers.
Every inverse term retains its whole affine carry and terminal oddness.
The identity L_(i+1)=L_i(1+1/(3x_i)) gives L_i>=y and the limit
L(y)=lim_i L_i(y) in [y,infinity].

Before the first hit of 1, set F_i=v_2((3-2^(a_i))x_i+1),
R_i=F_(i+1)-F_i+a_i and B_N=sum_(i<N)w_(i+1)R_i.

### Candidate payment and a fully guarded counterfamily

After an odd prefix with A consumed powers of two, retain the complete
conductor D=2^(A+1), including terminal oddness. Once its least positive
representative is the actual source y, its source cylinder is

    C={y+jD:j>=0}.

With the prescribed original weights, its relative non-source mass is

    U(C,y)=y^2 sum_(j>=1)(y+jD)^(-2).

The tested candidate was to fund a new recharge by a fixed multiple of
w_0 U(C,y), or by a fixed multiple of w_0 times the Shannon entropy of
the normalized conditional source weights. These are nonlinear,
full-prefix quantities; no finite-residue profile or free phase average
is used.

Construct arbitrarily long inverse chains ending at x_k=11. At each
backward step choose a>=2 for which

    z=(2^a x-1)/3

is an odd integer not divisible by 3. Such a choice always exists:
among three admissible exponents spaced by two, 2^a x modulo 9 runs
through 1,4,7, so two resulting z are nonzero modulo 3. Also z>x.
Thus each constructed original y_k is a positive integer with a
nonrepeating actual prefix of length k, all its valuations at least two,
ending at 11. It then follows 11,17,13,5,1. These are convergent sources,
not hypothetical divergent witnesses.

Write the full prefix as 11=(3^k y+B)/Q, Q=2^A. For k>=2,

    t=y/D=(11-B/Q)/(2*3^k)<11/(2*3^k)<1.          (A7)

Therefore y is the least positive representative of the *whole* guarded
class, and U<2t^2. Its other source lifts are actual paths to
11+2*3^k*j, with the same complete valuation word. They are not assigned
fractional singleton counts.

At 11 the next valuations are 1,2, and F_k=2,F_(k+1)=4, so R_k=3.
For every prefix step with a>=2,

    x_(i+1)-1 <= (3/2^a_i)(x_i-1).

Consequently c_k(y-1)>=10, giving the original-price lower bound

    y^2*w_(k+1)*R_k
      = (27/1156)*y^2*c_k^2 > 675/289.            (A8)

In contrast, U<121/(2*9^k) tends to zero. Hence **no universal finite
coefficient C** can satisfy

    w_(k+1)R_k <= C*w_0*U(C,y)

on all actual reachable states. This is an exact failed construction,
not a fit to a finite numerical table. The executable evidence checks k through 40 and retains both affine coordinates and the terminal oddness bit.

### Shannon entropy does not repair the remaining-uncertainty account

Put r_j=(t/(t+j))^2, U=sum_(j>=1)r_j, p_0=1/(1+U),
p_j=r_j/(1+U). In natural-log units the conditional entropy is

    H=log(1+U)+(1/(1+U))*sum_(j>=1)r_j log(1/r_j).

For 0<t<=1, use sum j^(-2)<2,
log(j+1)<=sqrt(j), and sum j^(-3/2)<=3 to obtain

    H <= t^2[8+4 log(1/t)] -> 0.                 (A9)

Together with (A8), this refutes every fixed-C payment from w_0 H too.
More generally it refutes a payment from any uniformly bounded multiple
of a posterior functional tending to zero on these concentrating
probability vectors. It does **not** refute an arbitrary function of y,
the cofactor, earlier deposits, or the whole physical history.

### Retained-information payment: keep past information instead of discarding it

The counterfamily above does not defeat an escrow that remembers past
information. Test that repair explicitly. Normalize the odd-source prior
by Z=sum_(odd y)y^(-2)<2, set pi(y)=1/(Z*y^2), and let
I_N=-log2 pi(C_N). Along one actual source,

    0<=I_N<=-log2 pi(y)<log2(2*y^2).

The proposed payment with the inherited run-comparison coefficient was

    B_y(N) <= w_0 F_0+(9/2)w_0 I_N.              (A10)

It is **false** at y=27,N=40<tau=41. Exact rational calculation gives

    27^2 B_27(40)>60,
    F_0+(9/2)I_40 < 2+(9/2)*11=103/2.

This refutes (A10), including its initial-fuel allowance. It does not
refute every larger coefficient or arbitrary source-dependent credit.
A universal information-budget bound would also impose an additional
quantitative occupation bound, so it is not substituted for the
rate-free target.

**Post-mortem for the nonlinear attempt.** Full source identification is
not usable fuel by itself. Once one original is isolated, posterior
uncertainty can be negligible while its actual numerator still generates
recharge. A repair must retain an already deposited source/cofactor
credit, or a separate arithmetic mechanism controlling sustained
creation; it cannot repeatedly pay from the shrinking remaining
uncertainty. The tested past-information price is insufficient. No
bounded lower estimate for unrestricted retained credit has been obtained.
This is the exact unresolved input, not a prohibition on nonlinear
history dependence.
