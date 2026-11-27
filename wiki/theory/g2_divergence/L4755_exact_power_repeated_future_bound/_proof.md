---
name: theory/g2_divergence/L4755_exact_power_repeated_future_bound/_proof
title: Proof of the exact-power repeated-future bound
desc: An invariant interval excludes all dependent targets and controls their heights; ordinary endpoint integrality supplies the precision.
tags: []
sources:
- Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory 61 (1996), 311-342, Theorem 3.
created: 2026-10-27T11:41:20Z
updated: 2026-10-27T11:41:20Z
---

# Proof of the exact-power repeated-future bound

***

All logarithms are natural and v_2(2)=1. The notation is that of
[[theory/g2_divergence/L4755_exact_power_repeated_future_bound/_index|L4755]].
For every nonempty word u, 3^o>2^t, since each of 9/8 and 27/16
is greater than one. Thus Q is a positive odd integer. The exact affine
identity is

```text
2^T_w f_w(z)=3^O_w z+E_w.
```

## A bounded real interval with a literal dyadic guard

Define h_d(s)=(2^(d+1)s+2^d)/3^d. The maps h_2 and h_3 are
strict contractions preserving I=[8/11,4]. Composition in word order
gives h_w(s)=(E_w+2^T_w s)/3^O_w. Its fixed point for u is E/Q,
which belongs to I. Consequently

```text
M=(E_0+2^T_0 E/Q)/3^O_0 belongs to [8/11,4],
H=Q*3^O_0*(22M-7),
9Q*3^O_0 <= H <= 81Q*3^O_0.                    (1)
```

Every denominator here is odd. The carry E_w of a nonempty word has
dyadic valuation equal to its first depth: its first summand has that
valuation, and every later summand has strictly larger valuation.
If v is nonempty, the added term 2^T_0 E/Q has larger valuation
than E_0. If v is empty use E/Q directly. Hence

```text
v_2(M)=first_depth(vu) belongs to {2,3}.          (2)
```

Set alpha=-H/(7Q). The integer H is odd, so alpha is a rational
2-adic unit. If alpha and 3 were multiplicatively dependent, prime
factorization of a rational number would give alpha=-3^r for an
integer r. By (1), the only possibilities are r=O_0+1 or O_0+2.
They force M=14/11 or 35/11, of dyadic valuations one and zero.
Both contradict (2). All dependent possibilities are therefore excluded.

For rational logarithmic height h, (1) gives

```text
h(alpha) <= log(81Q*3^O_0) < (O_0+o+4) log 3.   (3)
```

This charges the full prefix and period. No bound on their lengths is
assumed.

## The published two-logarithm estimate

The external premise is
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent Theorem 3]].
For multiplicatively independent rational 2-adic units alpha_1,alpha_2
and positive integers b_1,b_2, its rational specialization is

```text
v_2(alpha_1^b_1-alpha_2^b_2)
 <= 48/(log 2)^4
    * max{log b'+log log 2+0.4, 10 log 2, 10}^2
    * log A_1 log A_2,
b'=b_1/log A_2+b_2/log A_1,
log A_i >= max{h(alpha_i),log 2}.                (4)
```

The field parameters are p=2 and D=f=g=1. Negative rational units
are allowed. **Source status:** the primary statement and its setting
are checked and used as published; the published proof is not rederived
or verified by the finite evidence.

Take alpha_1=3, alpha_2=alpha, b_1=k+O_0, b_2=1,
log A_1=log 3 and log A_2=(O_0+o+4)log 3. Equations (1)--(3)
verify the hypotheses, and

```text
b' <= (k+O_0+1)/log 3,
exp(0.4) log 2 < log 3,
48(log 3)^2/(log 2)^4 < 252.
```

Thus the maximum in (4) is at most B=max{10,log(k+O_0+1)}.
For example, the outward bounds
.6931<log 2<.6932, 1.0986<log 3<1.0987 and exp(.4)<1.492
certify the constants; the evidence reconstructs them from convergent
series with rational remainder bounds. Multiplication by the odd unit
7Q leaves v_2 unchanged, proving the upper inequality of the claim.

## Precision from one ordinary orbit

Let y_0 be the actual endpoint of v. The form Qy+E is multiplied by
3^o/2^t on applying u. Its value at the endpoint of u^m is an
integer; since 3 is odd, 2^(mt) divides Qy_0+E. Substituting the
same original Z_a gives

```text
Qy_0+E=[7Q*3^(k+O_0)+H]/(22*2^T_0).             (5)
```

The denominator contributes T_0+1 dyadic factors. Equation (5)
proves the lower inequality. Its numerator is positive, so the valuation
is finite. This completes the proof of L4755.

If v is empty, (o+4)/t<=2: writing l=|u|>=1 gives
o=t-l and t+l>=4.
The strict extra bit in the lower bound yields
m<504 max{10,log(k+1)}^2. In particular, a future surviving time
4a cannot repeat a single period through that horizon if its period time
satisfies

```text
t <= 4a/[504 max{10,log(3a+3)}^2+1].             (6)
```

Such a prefix would contain at least floor(4a/t) repeats, contradicting
the preceding strict bound. Equation (6) allows the period length to
grow with a. It imposes no restriction on arbitrary nonperiodic switching.

## Controls and scope

The original exponent k and every endpoint in (5) belong to one fixed
positive ordinary root. Replacing 3^k by an arbitrary nearby integer
invalidates (4); the explicit nonpower in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/repetition_limits|the limitation tests]]
violates the resulting false repetition bound. For 3x-1, the positive
depth-two cycle z=4 has the zero form Qz+E=4-4=0, so the nonzero
logarithmic argument does not apply. A literal 5x+1 prefix passes the
algebraic checks; this theorem concerns the stated base-three family,
not all quinary orbits.

The invariant interval, independence and height tests cover 3,906 finite
(prefix,period) pairs. Exact valuations on the required power fixtures
and the finite-cover record cover 389 decompositions. These checks test
the specialization and its conventions. The proof above supplies the
universal argument; they do not supply an independent verification tier.
