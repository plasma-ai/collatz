---
name: theory/g2_divergence/L4388_rational_center_clean_lifts/_proof
title: "Proof: Uniform clean margins at rational periodic centers"
desc: "Positive integer lifts of a negative nonintegral rational center have a uniform finite-horizon residue margin, with their full certificate price retained."
tags: []
sources: []
created: 2026-10-27T11:13:00Z
updated: 2026-10-27T11:13:00Z
---

# Proof: Uniform clean margins at rational periodic centers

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

Integral negative centers do not exhaust the original arithmetic.
Nonintegral negative rational centers have an exact residue margin.

Let a word w of length L have P=3^O>Q=2^L and positive z-deposit
E. Its fixed point is -a/b, with

```text
a=E/gcd(E,P-Q),  b=(P-Q)/gcd(E,P-Q),
gcd(a,b)=1,      gcd(b,6)=1.
```

Write its negative periodic phases as -a_j/b. The reduced denominator
is unchanged. Every a_j is positive: if the cycle entered z>=0, the
positive-deposit branch recurrences could not return it to z<0.

For a prescribed r choose a positive lift satisfying

```text
b z_0+a=C 2^(rL).
```

The parity-cylinder induction gives the first rL original branches w^r.
For every t<=rL the exact identity is

```text
b z_t+a_j=C 2^(rL-t)3^O(t).                         (R1)
```

This is one positive integer history for each r, not refreshed lifts
within that history. Let N=rL and choose an available M=3^J>a_j.
Because J<=O(t),

```text
b(z_t mod M)+a_j=sM.
```

If b>1 then 1<=s<=b-1: the left side is positive and less than
(b+1)M, while s=b would force b|a_j, contradicting reduction.
The finite tail satisfies

```text
0<=f_t=a_j/b-((P_t/2^t)/(P_N/2^N))a_N/b < a_j/b.
```

It follows that

```text
(z_t mod M)+f_t < sM/b <= (1-1/b)M.                 (R2)
```

The window is event-free with relative margin strictly greater than
1/b. For b=1 the same calculation has s=1; it remains clean at a
finite horizon but its margin can approach zero. That is exactly the
integral-center boundary case of [[theory/g2_divergence/L4387_finite_shadow_scope/_index|L4387's horizon comparison]].

Along a repeated expanding word the canonical weight at phase j is
(1+a/b)(P_t/2^t)-a_j/b, so its levels tend to infinity. For any
fixed h, eventually 3^(ell_t-h)>max a_j. Long clean stretches in
these finite lift families are therefore proved, not inferred from
event-frequency measurements.

### Explicit shallow-pd first test and original primitive pair

For w=111100,

```text
P=81, Q=64, E=48, fixed z=-48/17,
(a_j)=(48,72,108,162,243,113).
```

The rational periodic word has depths (4,3,2,1,0,0) and pd phases
0,1,2. It satisfies formal H2 with depth bound 2; it is not a positive
integer orbit.

For r a multiple of four, take the positive integer lift

```text
z_0=(14*2^(6r)-48)/17,  x_0=z_0-1.
```

It follows w^r. The complete center certificate is primitive (17,48):

```text
17z_0+48=14*2^(6r),
nu=6r+1,  height=65,  surplus=6r+1-log_2 65.
```

Its nonzero same-seed surplus stays below log_2 z_0 by the exact integer consumer.
Ordinary prefix reconstruction gives this same congruence. No hidden
primitive gain is contributed by normalization or scalar content.

For r=32,64,128, each tested integer was run to the terminal 1,2
cycle before assigning global original pd labels. Exact counts in the
region where (R2) applies are:

| r | h | tested times | original pd times | pd depth <=2 | events |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 32 | 0 | 108 | 54 | 16 | 0 |
| 64 | 6 | 133 | 67 | 20 | 0 |
| 128 | 6 | 517 | 258 | 84 | 0 |

Certificate precisions are 193,385,769; each surplus is its precision minus log_2(65). Further exact cases use the calibration
words 1101110 and 1110110, with centers -172/115 and -136/115,
and the integral-center control 110, with center -4.

The uniform residue-margin proof is about prescribed finite prefixes.
The displayed global pd assertions are about these completed actual
orbits, not all r. The seed changes with r. For one fixed positive
z_0, divisibility of 17z_0+48 by 2^(6r) for unbounded r is
impossible; the periodic formal limit is -48/17. These are not a
counterexample to L528 or a fixed-seed supplier.

**Post-mortem:** shallow-pd word geometry need not approach an integral
negative cycle. A reduced odd denominator can keep the floors uniformly
away from the event boundary. This defeats a finite/local inference
from that geometry to integral-center events. It does not defeat an
H2-plus-divergence argument using one fixed positive integer. Recognizing
a rational center does yield a repetition certificate, but its cofinal
occurrence and denominator/precision control remain GAP W.
