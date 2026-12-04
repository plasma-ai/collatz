---
name: theory/g2_divergence/L4985_p5_affine_run_irrationality/_proof
title: 'Proof of irrationality for affine P5 run lengths'
desc: |
  The exact carry dictionary and Gaussian coefficient identity give a nonzero integer norm contradiction.
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# Proof of irrationality for affine P5 run lengths

***

Set `A=8/9`, `B=16/27`, and normalize `u=(z+4)/36`. The two blocks are

```text
h_2(u)=9u/8,                 h_3(u)=(27u-1)/16.
```

Their two-adic inverse contraction determines one two-adic seed for every
infinite word. For `W_(a,b)=prod_(j>=1)(2^(a*j+b) 3)`, with integers
`a>=1`, `b>=-a`, summing exactly at the three letters gives

```text
u(W_(a,b)) = A^(a+b)/27 * F_q(t),
q=A^a,                       t=B*A^(2a+b),
F_q(t)=sum_(k>=0) q^(k(k-1)/2)t^k.                 (QD)
```

The series converges both really and two-adically, but their sums are not
identified. In particular W* has `q=8/9`, `t=1024/2187`.
An ordinary or rational P5 realizer would make the two-adic value in (QD)
rational. It is therefore enough to prove that this value is irrational.
Finite prefixes and finite changes before an affine tail preserve irrationality
because their endpoint maps are invertible affine maps over Q.

## Explicit approximants, nonzero remainder and height

For n>=1 set

```text
Q_n(T)=sum_(j=0)^n (-1)^j q^(n*j) [n choose j]_q T^j,
P_n(T)=[Q_n(T) F_q(T)]_(degree<=n).
```

The Gaussian polynomial identity

```text
prod_(ell=n+1)^(2n)(1-q^ell X)
 = sum_(j=0)^n (-1)^j q^(n*j+j(j+1)/2) [n choose j]_q X^j
```

can be proved by multiplying one factor at a time. Substituting X=q^(-k)
shows that the coefficients of `Q_n F_q-P_n` vanish for n+1<=k<=2n.
For k>=2n+1 the coefficient is exactly

```text
r_k=(-1)^n q^[k(k-1)/2+(3n^2+n)/2-n*k]
       * prod_(ell=n+1)^(2n)(1-q^(k-ell)).          (R)
```

Every product factor is a two-adic unit. Since `v_2(q)=3a` and
`v_2(t)=6a+3b+4`, the evaluated remainder has unique lowest-valuation term
at k=2n+1. Consecutive valuations increase by
`3a(k-n)+(6a+3b+4)>0`. Thus it is nonzero and has exact valuation

```text
V_n = 3a*n(3n+1)/2 + (6a+3b+4)(2n+1).             (V)
```

The coefficients of `[n choose j]_q` are nonnegative integers of degree
`j(n-j)`. Hence the maximum q degree of a term of Q_n is
`2nj-j^2<=n^2`. For P_n, a term at degree k<=n has q degree at most

```text
2nj-j^2+(k-j)(k-j-1)/2 <= 2nk-k^2 <= n^2.
```

Both polynomials evaluated at t therefore become integers after multiplying by

```text
D_n=3^[2a*n^2+(4a+2b+3)n].                        (D)
```

For real 0<q,t<1, `[n choose j]_q<=binomial(n,j)` yields the sufficient
finite height bounds

```text
|Q_n(t)| <= (1+t)^n,
|P_n(t)| <= (1+t)^n/(1-t).                         (H)
```

Suppose the **two-adic** value F_q(t) equals c/d in Q, with integers d!=0.
Then `M_n=D_n(c Q_n(t)-d P_n(t))` is a nonzero ordinary integer by (R)--(V),
and

```text
v_2(M_n) >= V_n,
|M_n| <= (|c|+|d|/(1-t)) D_n (1+t)^n.
```

But

```text
V_n-log_2(D_n)-n log_2(1+t)
 = a*(9/2-2log_2(3))*n^2 + O_(a,b)(n) -> +infinity.
```

This contradicts `2^v_2(M_n)<=|M_n|`. Therefore F_q(t), u(W_(a,b)), and
the corresponding z seed are irrational in Q_2. **This proves exclusion of
the stated eventually affine-run family**, including W*. No distribution,
word multiplicity, or approximate realizer is substituted for an integer.

## Source comparison and controls

The polynomial construction is classical. [[../library/zudilin_2005_tschakaloff_irrationality/_index|The Tschakaloff source card supplies historical context]], not a two-adic theorem imported into this proof.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|The steady-drift argument, section 7b, uses the same Gaussian identity at other rational parameters]].
The present q,t, clearing exponents and nonzero valuation are derived above.
No literature-priority claim is made.

For the signed ternary map the affine normalization changes sign; a rational
seed for a nonperiodic affine ramp would still imply a rational value of F_q.
Periodic signed cycles have no increasing run-length tail and survive. The
all-two cycle z=4 gives u=0, a rational fixed point, outside (QD)'s family.

For an odd multiplier p, the same block normalization gives `A=8/p^2`,
`B=16/p^3`. The leading height comparison becomes

```text
9/2 > 2log_2(p),     equivalently p^4 < 2^9.
```

Three passes (`81<512`); five fails (`625>512`). At n=64 in the base
quinary comparison, the raw valuation is 19818 while the clearing power is
`5^8640>2^19818`. This is failure of this unreduced height certificate, not
proof that no better quinary approximants exist. The ordinary quinary cycles
`1,3,8,4,2` and `13,33,83,208,104,52,26` are replayed unchanged.
