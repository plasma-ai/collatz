---
name: theory/spine_potential/record_incidence/L8728_local_digit_inverse_rank_barrier/_proof
title: "Proof of the local digit inverse-rank barrier"
desc: "Positive finite shadows and complete rational digit periods bound every rank in the specified class."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Proof of the local digit inverse-rank barrier

***

The map F has branches 3k/2 on even positive k and (9k+1)/8 on k=7
modulo 8. This is a finite-shadow obstruction to a uniform rank class,
not a fixed-window counterexample or an infinite positive path.

## 1. The proposed supplier

Let I(n) be the number of legal backward steps from n under

```text
G_A(n)=2n/3             (3 divides n),
G_B(n)=(8n-1)/9         (n=8 mod 9).
```

These steps strictly decrease a positive integer, so I(n) is always finite.
A bound

```text
I(n) <= C log2(n+1)+O(1),       C <= 1/log2(3/2),               (1)
```

would exclude an infinite positive forward path. Indeed, on such a path
I(k_j)=I(k_0)+j and, if B_j counts B letters,

```text
k_j+1 <= (k_0+1)(3/2)^j(3/4)^(B_j).
```

Here B_j tends to infinity: an infinite final A run would require a positive
integer divisible by every power of two. The strict-C case of (1) contradicts
linear growth of I, and its equality case contradicts the unbounded B_j loss.
The trivial backward contraction supplies only C=1/log2(9/8), not (1).

We tested ranks of the form

```text
Phi(n)=c log2 n + sum_(e=0,1; p=2,3) H_(p,e)(n+e).             (2)
```

Each H is an arbitrary signed linear combination of contiguous digit-block
counts, of lengths at most b, in the finite base-p expansion without leading
zeros. The coefficients are real and c need not be positive. This includes
order within b adjacent digits, and signed corrections; it is not merely a
nonnegative histogram charge.

An arbitrary bounded correction to (2) is allowed too; it disappears in all
the asymptotic tests below. The rank requirement, allowing amortization, is:
for some fixed h>=1,

```text
Phi(F^h(n))-Phi(n) >= h                                      (3)
```

whenever h forward steps are legal. Adding a constant to Phi is harmless.

Combine all shorter block weights into a weight on the length-b edges of the
base-p de Bruijn graph. Its stationary mean on a digit process is the expected
combined weight of one edge. Let ell_(p,e) and u_(p,e) be bounds on every such
stationary mean, for example the minimum and maximum directed-cycle means.
Deleting cycles from a finite graph path proves

```text
ell_(p,e) log_p n - O(1) <= H_(p,e)(n)
                          <= u_(p,e) log_p n + O(1).
```

The constants absorb the finitely many shorter boundary blocks. The tested
envelope certificate is

```text
C_low = c + sum ell_(p,e)/log2 p >= 0,
C     = c + sum u_(p,e)/log2 p.                              (4)
```

It proves Phi is bounded below and Phi(n)<=C log2 n+O(1). Iterating G in
blocks of h, until fewer than h steps remain, then gives
I(n)<=Phi(n)+O(1)+h and therefore the corresponding logarithmic depth bound.
Thus (3)--(4), with C at or below the coefficient in (1), would solve positive A/B exclusion.

**Scope:** (4) certifies the two digit systems separately. A sharper bound using
constraints on their simultaneous realization by the same integer is outside
this class. A block rank might have an actual bound better than its separate
cycle-mean envelope; the argument below does not exclude that possibility.

## 2. Positive finite shadows supply necessary inequalities

Fix a nonempty word V, of length m, with affine map

```text
F_V(x)=(a x+b_0)/d,  a=3^r, d=2^L, q=a-d>0,
p_V=-b_0/q in [-1,0].
```

For N>=1, choose n_0 in [0,d^N) with q n_0+b_0 divisible by d^N, and put
z_0=(q n_0+b_0)/d^N. For each integer j>=1,

```text
n_j=n_0+d^N j,
F_(V^N)(n_j)=n'_0+a^N j,
n'_0=(a^N z_0-b_0)/q.                                     (5)
```

These are positive ordinary integer paths with literal code V^N. To see
legality, the rational periodic point has the required first-letter binary
cylinder at every phase. Agreement with it modulo d^N supplies every finite
prefix divisibility; equivalently pull back each inverse affine branch. The
endpoint formula follows by iterating about p_V. Its integrality also follows
from a=d mod q. No infinite positive realization is used.

For a base-p block function H, let mu be its mean under independent uniform
digits, and let sigma(p_V+e) be its mean along the eventually periodic p-adic
expansion of p_V+e. Then (3), applied along (5) with mN divisible by h,
implies

```text
m <= P log2(a/d)
      + L sum_e (mu_(2,e)-sigma_(2,e)(p_V))
      + r sum_e (sigma_(3,e)(p_V)-mu_(3,e)),                 (6)
```

where P=c+sum mu_(p,e)/log2 p. Formula (6) also holds after averaging several
words with the same (m,L,r).

Here is a proof of the averaging step, including its order of limits. For an
arithmetic progression x_j=x_0+M j, write v=v_p(M), remove the fixed v low
digits, and consider the remaining progression with p-unit step U. As the
number Z of samples tends to infinity, the mean block sum on that progression
is mu log_p(UZ)+O(1)+o(1). The O(1) bound depends on the block function, not U.
For digit positions below half of log_p Z, count complete residue periods: the
total error is O(p^(b+floor(log_p Z/2))/Z). For higher positions, compare with
the uniform real interval: the total sampling error is O(U/p^floor(log_p Z/2)).
Both vanish for each fixed U. The real interval average differs from
mu log_p(UZ) by a bounded amount, by summing the endpoint errors of its digit
periods. A fixed initial offset changes only o(1) in this limit. The fixed low
digits add their actual block sum minus mu*v, with a bounded boundary error.

In (5), source binary digits have a fixed prefix of length LN equal to that of
p_V; endpoint binary digits have no fixed prefix. Endpoint ternary digits have
a fixed prefix of length rN equal to that of p_V; source ternary digits have
none. The same is true after adding e. First let Z tend to infinity at fixed N.
The mean logarithm difference tends to N log2(a/d). Then let N tend to
infinity. Each fixed rational center has an eventually periodic expansion, so
its prefix block mean tends to sigma with O(1/N) error. Dividing the rank
inequality by N proves (6). Uniformity in Z as N varies is not assumed.

## 3. The six rotations of AB^5 block all widths through nine

Take the six cyclic rotations of V=ABBBBB. All have

```text
m=6, L=16, r=11, a=177147, d=65536, q=111611.
```

Their centers are, in cyclic order,

```text
-52562/q, -59123/q, -64955/q,
-70139/q, -74747/q, -78843/q.
```

The exact rational digit recurrence

```text
digit = numerator * denominator^(-1) mod p,
next numerator = (numerator-denominator*digit)/p
```

computes their eventually periodic expansions. Each binary period has length
111610 and each ternary period length 55805. Adding 1 changes no eventual
block frequencies: its carries terminate for these nonintegral centers.

Average the six stationary period measures. For width nine, every one of the
512 binary blocks occurs, and its total count in the six periods is at least
1302. Every one of the 19683 ternary blocks occurs, with total count at least
15. Consequently these averaged measures dominate uniform block measure by
the factors 1-epsilon_p, where exactly

```text
epsilon_2 = 253/55805 < 1/200,
epsilon_3 = 2639/22322 < 3/25.                              (7)
```

These finite assertions are checked by the retained evidence, through the literal
rational recurrence and full cyclic block counts, not sampled digits. The
same bounds apply to every smaller width by taking marginals.

If a stationary digit measure sigma dominates (1-epsilon) times uniform
measure, then sigma=(1-epsilon)*uniform+epsilon*nu for another stationary
measure nu. Its mean lies between ell and u. Therefore

```text
mu_2-sigma_2 <= epsilon_2 (mu_2-ell_2),
sigma_3-mu_3 <= epsilon_3 (u_3-mu_3).
```

From (4), 0<=P<=C. Also

```text
sum_e(mu_(2,e)-ell_(2,e)) <= P,
sum_e(u_(3,e)-mu_(3,e)) <= (log2 3)(C-P).
```

Averaging (6) over the six rotations now gives

```text
6 <= P [11 log2 3-16+16 epsilon_2]
      +(C-P) [11(log2 3) epsilon_3]
  <= C max(11 log2 3-16+16 epsilon_2,
           11(log2 3) epsilon_3).                         (8)
```

Since 3^5<2^8, log2 3<8/5. The two entries of this maximum are respectively
less than 42/25 and 264/125. Thus

```text
C > 125/44 > 12/7 > 1/log2(3/2).                           (9)
```

The last inequality uses 3^12>2^19. This proves that **no rank (2) using digit
blocks of width at most nine, with the separate envelopes (4), can supply the
needed inverse-depth coefficient**, even with arbitrary signed weights and
any fixed step grouping h. The bound in (9) uses only exact rational comparisons.

## Controls and verification record

For native minus, the positive B fixed point 1 already forbids a strict
inverse rank, and backward depth is infinite. Native five has branches
(5k-1)/2 on odd k and 5k/4 on k divisible by four; the exponents and
thresholds above are not transferred to it.

The finite replay enumerates all six binary and ternary periods, their full
cyclic block counts, and positive shadows at repetition depths 1,2,4,8,16.
The passage to arbitrary N is the averaging proof, not the finite test.
This is author-recorded, with no independent review. A genuinely joint
envelope for the same integer, nonlocal weights, and widths above nine
remain outside the theorem; none is supplied here.
