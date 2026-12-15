---
name: theory/g2_divergence/L13895_odd_return_square_classes
desc: |
  On one positive orbit missing one, the prime kernels of
  the shifted corrections through odd date N have binary
  rank at least (2/5-o(1)) sqrt(N). Products of any fixed
  number of them have the full order of distinct square
  classes. No upper bound contradicting this is known here.
tags: []
sources: []
id: L13895
statement: |
  Use positive odd x_0=x, 2^g_i x_(i+1)=3x_i+1 with x_(i+1) odd,
  G_i=sum_(j<i) g_j, D_i=2^G_i (x_i-1)-3^i x. Let K_i be the
  product of primes other than 3 of odd valuation in |xD_i|.
  Identify square classes by their prime exponents modulo two.
  Logs are binary. For integers N>=max(10000,1152+288 log x)
  with x_0,...,x_N>=7 and any integer 10<=r<=N/1000, some
  set of >N/(50r) dates i in [N/8,N) has no nonempty even
  selection of <=2r entries with square product of K_i.
  For r=floor(sqrt(N)/10) the binary rank on [N/8,N) is at least
  4r-2-log(r+1). On every fixed path missing one this holds
  eventually and for each fixed k>=1 the number of square
  classes of products of k kernels at distinct dates in this
  interval is of order N^k. For every fixed odd start, reaching
  one is equivalent to the lower limit of the indicated rank
  divided by sqrt(N) being zero.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T13:53:41Z
updated: 2026-12-15T13:53:41Z
---

# theory/g2_divergence/L13895_odd_return_square_classes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13895_odd_return_square_classes/_proof|_proof]]: Compare the square root of an integer product with its
truncated power series at two and over the reals. Use
the first selected unit gap to fix the valuation of
the error. Count relations using two additional bits.

***

**A single path missing one forces at least $(2/5-o(1))\sqrt N$
independent square classes between odd dates $N/8$ and $N$.**

## Statement

Use positive odd returns from $x_0=x$. Write
$$
 2^{g_i}x_{i+1}=3x_i+1,\qquad
 G_i=\sum_{j<i}g_j,\qquad D_i=2^{G_i}(x_i-1)-3^i x,\qquad
 K_i=\prod_{p\ne3,\ v_p(|xD_i|)\ {\rm odd}}p.
$$
The $D_i$ are odd. Regard each $K_i$ as the vector of its prime
exponents over $\mathbb F_2$. Let $R_N$ be the rank of these vectors
at dates $N/8\le i<N$. All logs are binary.

Suppose $N\ge\max(10000,1152+288\log x)$ is an integer and the
odd sites $x_0,\ldots,x_N$ are all at least seven.

1. For any integer $10\le r\le N/1000$ there are more than
   $N/(50r)$ dates in this interval such that no nonempty even
   selection of at most $2r$ of their kernels has square product.
2. With $r=\lfloor\sqrt N/10\rfloor$,
   $$
                R_N\ge 4r-2-\log(r+1).                          \tag{1}
   $$

Every fixed odd start missing one satisfies these bounds for all
large $N$, including on an additional cycle. For each fixed
$k\ge1$, products at $k$ distinct dates in the interval then
represent $\asymp_k N^k$ different square classes. For each
fixed odd start,
$$
  x\ \text{reaches one}\quad\Longleftrightarrow\quad
             \liminf_{N\to\infty} R_N/\sqrt N=0.                \tag{2}
$$

## What it says

A square product is a linear relation among the vectors. The
first assertion rules out short even relations on many dates.
For (1) a single additional bit, together with the parity of
the selection size, suffices to use all the dates in a short
interval. The argument uses ordinary integer arithmetic and
power series. It does not assume a growth rate for the orbit.

## What it does not give

The bound concerns corrections. It need not hold for the prime
factors of the odd sites themselves. No estimate here forces the
lower limit in (2) to vanish.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_index|L13890]]
bounds a single kernel at a time, uniformly in the date outside
a small set of starting integers. Here the start stays fixed
and the test concerns products of kernels. A real estimate for
the remainder of a square root removes dependence on the height
of the current odd site.

## Standing

Author-recorded at tier 0. The proof is elementary and uses
neither a verification interval nor a density estimate.

## How to verify

Check the unique odd displacement, then the valuation of the
first omitted coefficient. Check the root sign separately for
mixed and constant signs. For the rank count include both
additional bits before bounding the dimension of the kernel.

## Roadmap

- [x] Exclude short even relations on one path.
- [x] Bound the rank without assuming a speed of escape.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the lower limit in (2) from above.
