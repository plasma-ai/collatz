---
name: theory/g2_divergence/L4390_selected_primitive_image/_proof
title: "Proof: Exact selected images, primitive precision and odd saturation"
desc: "The rank-two value-source image classifies odd-next membership and maximum primitive precision; odd index recovers precisely ordinary prefix pairs."
tags: []
sources: []
created: 2026-10-27T11:13:00Z
updated: 2026-10-27T11:13:00Z
---

# Proof: Exact selected images, primitive precision and odd saturation

***

## Conventions

Use the positive shortcut map x odd ->(3x+1)/2, x even ->x/2, and z=x+1.
The prefix identity is 2^t z_t=3^O(t)z_0+E_t. Put P_t=3^O(t),
c_t=E_t/P_t, ell_t=floor(log_3((P_t+E_t)/2^t)), k_t=O(t)-ell_t.
At a common refinement h>=0 use J_t=ell_t-h in [0,O(t)],
M_t=3^J_t, r_t=z_t mod M_t, u_t=(z_t-r_t)/M_t.
Original pd means a suffix maximum of 3v_2(z_t)-2t over the whole future.
For finite horizon N put xi_N=z_0+c_N and f_t=(P_t/2^t)(c_N-c_t).
For selected starts align v_i(s)=3^(Omega_s-k_(t_i+s)+k_(t_i))u_(t_i+s),
where Omega_s is the maximum modified count on the stated start set.
The innovation row is delta_s=2v(s+1)-3^(Omega_(s+1)-Omega_s)v(s).
For a selected vector N_s=gamma.v(s), T=max starts,
A=sum gamma_i 3^(h+k_(t_i))2^(T-t_i), B=2^T N_0-z_0 A.
Full primitive division always uses gcd(A,B); zero evaluation is never
assigned a finite precision or consumed.

## Argument

Fix a finite actual bank and order m. Let K be the saturated integer kernel
of the coefficient-sum row and delta_0,...,delta_(m-1). Write

```text
q(gamma)=N_0(gamma)/2^m,  S=T+m,
Lambda={(q(gamma),A(gamma)):gamma in K} subset Z^2,
B=2^S q-z_0 A.
```

The transport identity proves q is integral. Its parity equals that of
delta_m, since the intervening powers of three are odd. Thus the chosen
class is exactly q odd, not an unspecified nonzero vector in K.

Suppose Lambda has rank two, with triangular row basis

```text
(d,a), (0,c),  d,c>0.
```

Then the following are exact.

1. An odd-next class exists precisely when d is odd.
2. For q odd the complete primitive precision is
   max(0,S-v_2(A)), interpreting A=0 as precision zero. Indeed
   gcd(A,B)=gcd(A,2^S q), so its two-part is precisely
   2^min(v_2(A),S). All odd content is retained separately.
3. If d is odd, put beta=min(v_2(a),v_2(c)), with v_2(0)=infinity.
   The maximum primitive precision on the odd class is
   max(0,S-beta). It is attained by one of (d,a) and (d,a+c):
   if their valuations are unequal take the smaller, and if
   v_2(a)=v_2(c) take a. This proves attainment, not just a bound.
4. A target (q,A) can be multiplied by a positive odd integer into
   Lambda exactly when its coordinates in that triangular basis have
   odd denominators. For d odd this is the single retained congruence

   ```text
   d A-a q =0 mod 2^v_2(c).
   ```

   The rational basis coordinates are q/d and (d A-a q)/(dc).
   Clearing their least common denominator proves sufficiency; division
   by an odd multiplier proves necessity.

In particular, if d and c are odd, odd saturation is all of Z^2.
Its primitive image consists of exactly the integer primitive pairs
(a_*,b_*) with nonzero evaluation and

```text
nu=v_2(a_* z_0+b_*) <= S.
```

To prove the nontrivial direction, put a_*z_0+b_*=2^nu q_* with
q_* odd and target (q,A)=(q_*,2^(S-nu)a_*). Clear an odd multiplier
into Lambda. The complete resulting pair is that same odd multiplier
times 2^(S-nu)(a_*,b_*); removing the entire gcd gives the proposed
primitive pair. Conversely every selected pair has precision at most S.
This is a classification of membership with unrestricted coefficient
cost, not an affordable-lift theorem.

If the image has rank one, every nonzero full pair has the same primitive
direction up to sign. An odd class may exist, but increasing a scalar
only increases the full content. The control x_0=2^300-1 on starts
290--299, m=4,h=6 has primitive image (1,0) and precision 300,
although S=303. Sourceful and odd-next do not mean that all S bits survive.

The four retained rank-two banks at x_0=1980976057694848447 have exact
images, in these coordinates,

| Starts | m | h | Image basis |
| --- | ---: | ---: | --- |
| 378--383 | 2 | 6 | (1,0), (0,3^245) |
| 374--383 | 4 | 6 | (1,0), (0,3^242) |
| 374--383 | 4 | 30 | (1,0), (0,3^267) |
| 372--383 | 5 | 6 | (1,0), (0,3^241) |

Their maximum possible primitive precisions are respectively 385,387,387,388.
Their poor earlier LLL-attained surpluses were never bounds for the whole
image. Odd saturation here gives precisely ordinary prefix reconstruction.
It supplies no surplus exceeding the fixed-seed consumer, and no bound on
the coefficients used to lift an ordinary prefix pair.
