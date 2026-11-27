---
name: theory/spine_potential/L10859_finite_source_horizon_consumer/_proof
desc: "Complete author proof that a finite source-priced defect estimate forces half-descents and eventual periodicity."
tags: []
sources: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:24:48Z
---

# theory/spine_potential/L10859_finite_source_horizon_consumer/_proof

***

**Verification.** Author-recorded conditional proof. The uniform hypothesis is open, and no independent verification is claimed.

## Definitions and sufficient hypothesis

Use the positive shortcut map T, alpha=log_2(3),
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), and the actual sample times
tau_g. For each fixed positive original z put

```text
x_g=R^g(z), gamma(z)=min{g>=1:x_g<=z/2}, infinity allowed,
lambda_t(z)=3^o_t(z)/2^t,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4),
B_H=[2^H,2^(H+1)), W_H=sum_(z in B_H)w(z),
r=49/80, theta_g=((g+64)/64)^2, c=4/5,
V_(H,g)=sum_(z in B_H) w(z) 1_(g<gamma(z)) lambda_tau_g(z)^r,
N_H=2^ceil(5H/8),
Q_H(N)=sum_(0<=g<N)theta_g [V_(H,g+2)-c V_(H,g)]_+.
```

The source z, its weight, threshold, and actual orbit are unchanged at every
age. Computing Q_H(N) uses states through age N+1. It does not replace a
finite value by the complete future.

First assume the following full-defect hypothesis:

```text
There are C<infinity, beta<7/8 and H0 such that
Q_H(N_H) <= C W_H 2^(beta H) for every H>=H0.                 (FH)
```

It is enough to assume this for the tail g>=1 of Q_H(N_H); the g=0 term
has the unconditional bound O(W_H 2^(55H/64)) supplied by [[theory/spine_potential/L10860_two_window_source_moment/_index|the complete two-window bound]]. Thus the
unpaid part is a finite, but growing, complete-original-band estimate
at all ages 1<=g<N_H. The positive part is taken AFTER the band sum.

This changes the consumer. L10855's all-age bound at beta<5/16 pays
D by the incoming-law moment reduction. (FH) proves L529 by actual integer
half-descent and need not pay D. No implication from L529 to (FH) is known.
No assertion of strict logical weakening or K standing is made.

## 1. Exact finite boundary identity

For any nonnegative sequence V_g and any N>=0,

```text
sum_(g<N) [theta_g-c theta_(g+2)] V_g
 = V_0+theta_1 V_1-theta_N V_N-theta_(N+1) V_(N+1)
   +sum_(g<N)theta_(g+2)(V_(g+2)-c V_g).                    (1)
```

This follows by shifting the first term of the last sum two indices. It
also holds at N=0,1, where overlapping indices cancel. Since

```text
theta_(g+2)/theta_g <=1089/1024,
theta_g-c theta_(g+2)>=(191/1280)theta_g,
```

the two nonpositive outgoing terms give

```text
(191/1280) E_H(N)
 <= W_H+theta_1 V_(H,1)+(1089/1024) Q_H(N),
E_H(N)=sum_(g<N)theta_g V_(H,g).                            (2)
```

The [[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|original-weight first-window bound]] gives
V_(H,1)<=C1 W_H 2^(H/4). Its original-weight and parity hypotheses are unchanged.
Under (FH), for b=max(1/4,beta)<7/8,

```text
E_H(N_H)<=C2 W_H 2^(b H).                                  (3)
```

All statements so far are at finite horizons. No terminal contribution is
discarded with the wrong sign or identified with zero.

## 2. A surviving window has a large ordinary floor

Consider one size window from x>=2 to y=R(x), of length h=floor(log_2 x).
For an input u=T^i(x), 0<=i<h, ordinary positivity gives

```text
u>=x/2^i>=2^(h-i),
y+1 <= (3/2)^(h-i)(u+1) <= (u+1)^alpha.                    (4)
```

The second inequality uses h-i<=log_2(u) and 3/2=2^(alpha-1).
In particular u+1>=(y+1)^(1/alpha). This floor uses the actual terminal
integer y, not a residue average or a new source law.

For an original z in B_H and a window whose terminal sample still exceeds
z/2, y>2^(H-1). The integer inequality 3^17<2^27 gives alpha<27/17.
Consequently every ordinary input of that window is at least 2^J, where

```text
J= floor(17(H-1)/27)-1.                                    (5)
```

Indeed (4) gives u+1>2^(17(H-1)/27)>=2^(J+1), which is stronger than
u>=2^J. We will only use H>=4096, so J is positive.

Write the window's affine carry relative to its homogeneous multiplier as

```text
y/x = lambda_h(x) C(x),
C(x)=product_(odd inputs u)(1+1/(3u)).
```

Both u>=2^J and u>=2^(h-i) hold. Thus

```text
log C(x) <= (1/3)sum_(j=1)^h 1/max(2^J,2^j)
          <= (J+1)/(3*2^J) = epsilon_H.                    (6)
```

This bound is independent of x and h. A very large intermediate sampled
state does not turn the logarithmic window length into an unpaid factor.

If gamma(z)>=N_H, every window ending at x_g for 1<=g<N_H has the
terminal condition used above. Hence

```text
lambda_tau_g(z) = (x_g/z) / product_(j<g) C(x_j)
               > (1/2) exp(-g epsilon_H),  1<=g<N_H.       (7)
```

At g=0 the multiplier is 1. Since 17/27-5/8=1/216,

```text
N_H epsilon_H <= (16/3) H 2^(-H/216) <1/12,  H>=4096.      (8)
```

For the first inequality use ceil(5H/8)<=5H/8+1,
J>=17H/27-17/27-2, and J+1<=H. For the second, at H=4096 use
4096/216>18 and (16/3)*4096*2^-18=1/12. The function
H*2^(-H/216) decreases on integer H>=4096: the exact check
(4097/4096)^216<2 proves the successive ratio is below 1 there.

Since exp(1/12)<2, equations (7)-(8) imply

```text
lambda_tau_g(z)>1/4 for 0<=g<N_H,
lambda_tau_g(z)^r>1/4, since 0<r<1.                       (9)
```

This is a lower bound on an actually surviving finite head. It assumes
neither that the head eventually exits nor that its states are distinct.

## 3. A single long head contradicts the finite source budget

If z in B_H has gamma(z)>=N_H, its own term in E_H(N_H) gives

```text
E_H(N_H) >= [w(z)/4] sum_(g<N_H)theta_g
         >= w(z) N_H^3 / 49152.                            (10)
```

For the last inequality, (g+64)^2>=t^2 on g<=t<=g+1, so
sum_(g<N)(g+64)^2>=N^3/3. The [[theory/spine_potential/L10851_head_moment_decoupling/_index|source band bounds]] are

```text
w(z)>=2^(-7(H+1)/4),  W_H<=8*2^(-3H/4).
```

Together with N_H^3>=2^(15H/8), they yield

```text
E_H(N_H)/W_H >= c0*2^(7H/8),
c0=2^(-7/4)/393216 >0.                                    (11)
```

Equations (3) and (11) contradict each other for all sufficiently large
H, since b<7/8. Therefore, for some fixed finite Z and every z>=Z,

```text
gamma(z)<N_floor(log_2 z)<infinity.                        (12)
```

This is where the price of the individual positive original matters:
w(z)>0, with an explicit lower bound, prevents one long head from being
hidden in the band mean.

For any actual positive integer R-orbit, (12) allows repeated finite
half-descents until a sample is below Z. After every visit below Z, apply
R once and repeat this reasoning if needed. Thus the orbit visits the
finite set {1,...,ceil(Z)-1} infinitely often. Some actual positive
integer repeats. Since R iterates actual positive-length T windows, this
is also a repeat in the T-orbit. The T-orbit is eventually periodic.
This proves the conditional L529 conclusion.

At successive resets this applies a universal half-descent theorem to
another actual integer of the same orbit. It does not transport a band
average to that state, reprice the initial original's Green terms, or
claim those terms are paid by a fresh source weight. The distinction is
essential because the conclusion here is nondivergence, not a bound on
the global Green sum.

No finite census below the unknown Z is required for nondivergence. This
argument permits nontrivial positive cycles, all of which must meet that
finite core. It does not prove convergence to 1. On each resulting
positive cycle the affine return x=Lambda*x+C has C>0, so Lambda<1;
the full multiplier Green tail of each original source is therefore
finite. No cycle tail has been killed or claimed globally summable over
all originals. In particular D<infinity and the original fixed-v norm
remain unproved by this weaker consumer.


## From the stated tail hypothesis to the full defect

[[theory/spine_potential/L10860_two_window_source_moment/_index|The complete two-window moment estimate]] gives

```text
[V_(H,2)-(4/5)W_H]_+ <= C W_H 2^(55H/64).
```

Thus the stated g>=1 tail hypothesis implies (FH) with exponent
max(beta,55/64)<7/8. This proves the exact statement on the card.
The condition is sufficient; no converse from L529 is asserted.
