---
name: theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count
desc: |
  Fewer than five eighths odd departures force the
  endpoint to at most ten elevenths of the starting
  odd integer above one. Both constants are sharp.
tags: []
sources: []
id: L13818
statement: |
  For T(2x)=x, T(2x+1)=3x+2, let J_n(x) count odd
  departures among the first n steps. For every positive
  odd x>1 and n>=1, if 8 J_n(x)<5n then T^n x<=(10/11)x.
  The ratio 10/11 is attained. At equality 8 J_n(x)=5n
  strict descent can fail. For every positive integer x
  and n,k>=1 put Y=x+2^n k. Then 8 J_n(x)<5n iff
  2^(8n)(T^n Y)^8 < 3^(5n)Y^8. Every positive start
  reaches one iff for every odd x>1 there is one n with
  8 J_n(x)<5n. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-13T02:22:03Z
updated: 2026-12-13T02:22:03Z
---

# theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count/_proof|_proof]]: A product on odd departures bounds the gain
on a simple path. Removing a lap cannot lower the
bound. A short list of possible endpoints gives
the sharp ratio.

***

**Fewer than five eighths odd departures force a descent
to at most ten elevenths of the starting odd integer.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$. Let $J_n(x)$ count odd
values of $T^i x$ with $0\le i<n$. For every odd integer
$x>1$ and integer $n\ge1$,
$$
            8J_n(x)<5n\quad\Longrightarrow\quad
            T^n x\le \frac{10}{11}x .                          \tag{1}
$$
Both constants are sharp. At $x=11,n=5$ the ratio equals
$10/11$. At $x=7,n=8$ exactly five departures are odd and
the endpoint is eight.

For any positive integer $x$ and integers $n,k\ge1$, put
$Y=x+2^n k$. Then
$$
          8J_n(x)<5n\quad\Longleftrightarrow\quad
          2^{8n}(T^n Y)^8<3^{5n}Y^8 .                          \tag{2}
$$

## What it says

Every positive integer reaches one if and only if every
odd $x>1$ has at least one date $n$ with $8J_n(x)<5n$.
Equivalently each such $x$ admits one comparison on the
right of (2), even with $k=1$ and $2^n>x$ required.
A least exception would have $8J_n(x)\ge5n$ at every date.

## What it does not give

The argument leaves open the existence of a passing date
for every fixed $x$. The strict comparison in (2) at
$k=0$ fails for large $n$ at every fixed $x$ because
$3^{5/8}/2<1$ and the endpoint is a positive integer.

## What was on file and what is new

The ledger, theory, research and library were checked for
bounds on the odd count, the slope $5/8$, descent ratios
and lifts of binary classes. The issue here is a uniform
descent at the tested date including the contribution of
the additive constant. The proof gives both the optimal
cutoff for strict descent and the best ratio below it.

## Standing

The proof is elementary and uses only the shortcut rule.

## How to verify

Check the finite products by clearing denominators.
Check which multiple of three can occur, the sign of
the exponent on a removed lap and the three endpoint
pairs left after strict descent. In (2) keep the
positive lift and check counts one and two separately.

## Roadmap

- [x] Find a sharp descent threshold and the corresponding ratio.
- [x] Transfer the decision to every positive lift.
- [ ] Independent adversarial verification for tier 1.
- [ ] Find a passing date at every odd start above one.
