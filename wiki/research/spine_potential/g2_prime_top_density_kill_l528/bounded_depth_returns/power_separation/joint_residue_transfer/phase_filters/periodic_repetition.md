---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/periodic_repetition
title: Repeated futures after a fixed periodic past
desc: The two-logarithm repetition instrument retains the original coefficient and period, with zero banks and dependent targets handled explicitly.
tags: []
sources:
- Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory 61 (1996), 311-342, Theorem 3.
created: 2026-10-27T11:39:02Z
updated: 2026-10-27T11:39:02Z
---

# Repeated futures after a fixed periodic past

***

**Standing.** Author derivation using the same published theorem as
[[theory/g2_divergence/L4755_exact_power_repeated_future_bound/_index|L4755]].
No unrestricted boundary theorem or independent review is claimed.

Fix a nonempty past p on depths 2,3, with data (t_p,o_p,E_p) and
Q_p=3^o_p-2^t_p>0. Fix positive integers n,C such that

```text
Y=(C*3^(n o_p)-E_p)/Q_p
```

is a positive ordinary integer. Suppose its actual future begins v u^m,
where u is nonempty and v may be empty. Write (T_0,O_0,E_0) for
v, (t,o,E) for u, and Q=3^o-2^t. Put

```text
e=n o_p+O_0,
H=Q(Q_p E_0-E_p*3^O_0)+Q_p*2^T_0 E,
s=v_2(C),
G=O_0+o+g, 3^g>=max{C,4Q_p,2}, g a positive integer,
B=max{10,log(e+1)}.                                    (1)
```

The original n,C and p are fixed at every cut. The exact precision is

```text
T_0+mt <= v_2(CQ*3^e+H).                               (2)
```

To prove it, let y_0 be the actual endpoint of v. Direct substitution
gives

```text
Qy_0+E=(CQ*3^e+H)/(Q_p*2^T_0).
```

The form Qy+E multiplies by 3^o/2^t along u, so ordinary terminal
integrality forces 2^(mt) to divide Qy_0+E. The denominator Q_p
is odd, proving (2). Its numerator is positive.

As in L4755, M=(E_0+2^T_0 E/Q)/3^O_0 lies in [8/11,4].
Also E_p/Q_p lies in that interval, and

```text
H=Q_p Q 3^O_0 (M-E_p/Q_p),
|H| < 4Q_p Q 3^O_0.                                  (3)
```

The upper bound on (2) has the following exhaustive cases:

| Condition | Value or upper bound for v_2(CQ*3^e+H) |
| --- | --- |
| H=0 | s |
| H nonzero, v_2(H) different from s | min{s,v_2(H)} |
| H nonzero, v_2(H)=s, alpha=-H/(CQ) independent from 3 | s+252 G B^2 |
| alpha=3^r, d=|e-r| odd | s+1 |
| alpha=3^r, d=|e-r| positive and even | s+2+v_2(d) |
| alpha=-3^r, e-r even | s+1 |
| alpha=-3^r, e-r odd | s+2 |

In the third row, alpha is a rational 2-adic unit and (3) gives
h(alpha)<G log 3, including both numerator and denominator. Apply
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent Theorem 3]]
with b_1=e,b_2=1, log A_1=log 3, log A_2=G log 3,
p=2 and D=f=g_field=1. The calculation in L4755 bounds its maximum
by B and its remaining coefficient by 252G. Factoring CQ adds s.

A rational target dependent with 3 has the form plus or minus 3^r
for an integer r. In the positive case e=r would make Qy_0+E=0,
contradicting positivity. The last four rows are exact lifting-the-exponent
identities, also for negative r after removing an odd rational unit.
Thus no dependent or zero-bank exception is silently discarded.

The tests retain past slopes t_p/o_p=7/5,10/7,11/8 and the six
literal boundaries in [parameter_covers.md](parameter_covers.md). They
also test the three nontrivial progression records, always at fixed n,C.
Among 1,094 cases there are 37 unequal valuations, nine zero banks and
1,048 independent targets. Both dependent alternatives are checked
separately over positive and negative exponent differences.

The coefficient cost has not vanished: g includes log_3 C and the
original period denominator, while G includes the changing prefix.
For an uncompressed arbitrary primitive past, n=1 and C equals
endpoint minus root. These heights can be of leading order. The theorem
therefore controls repetitions inside a fixed history without supplying
arbitrary switching, uniform boundary coverage or an H2 consumer.
