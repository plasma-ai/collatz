---
name: theory/models_computation/tao_power_rate/L13892_odd_return_prime_profile
desc: |
  Through the typical descent time, distinct primes
  account for three quarters of the logarithm of a
  product of odd-return corrections for almost all
  starts. Each fixed positive multiplicity has an
  explicit share. The prime lower bounds persist
  simultaneously to a longer time.
tags: []
sources: []
id: L13892
statement: |
  Use positive odd starts X<x<=2X, X=2^b with b an integer tending
  to infinity. All logs are binary. Put x_0=x, g_i=v_2(3x_i+1),
  x_(i+1)=(3x_i+1)/2^g_i, G_i=sum_(j<i) g_j,
  D_i=2^G_i (x_i-1)-3^i x and A_n=product_(0<=i<=n) |D_i|.
  Put B=b/(2-log 3), L(A)=log rad(A) and S_r(A)=sum_(v_p(A)=r) log p.
  For fixed integers r>=1 outside o(X) starts at n=floor(B),
  log A_n=(1+o(1))B^2, L(A_n)=(3/4+o(1))B^2 and
  S_r(A_n)=((9/16)4^(1-r)+o(1))B^2. The L and S_r estimates
  hold as lower bounds simultaneously for floor(B)<=n<=
  floor(2^(b/(4(log b)^2))). On starts reaching one, the
  three asymptotics hold at first arrival with o(X) exceptions
  in the original sample. The same L asymptotic then holds for
  the set of primes over the whole path.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13891]
created: 2026-12-15T13:31:47Z
updated: 2026-12-15T13:40:16Z
---

# theory/models_computation/tao_power_rate/L13892_odd_return_prime_profile

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13892_odd_return_prime_profile/_proof|_proof]]: Count local parity patterns up to a stopping time.
Remove small primes and repeated powers at each
interior date. Compare the remaining primes at pairs
of dates and sum the weights of runs of gaps two.

***

**A gap of two halvings carries the same large primes
to the next correction. Counting runs of these gaps
gives the multiplicities in the whole product.**

## Statement

Use positive odd inputs $X<x\le2X$ for $X=2^b$ with positive
integer $b\ge2$. All logs are binary unless designated by $\ln$. Let
$x_0=x$, $2^{g_i}x_{i+1}=3x_i+1$ with $x_{i+1}$ odd,
$G_i=\sum_{s<i}g_s$, and put
$$
 D_i=2^{G_i}(x_i-1)-3^i x,\qquad
 A_n=\prod_{i=0}^n |D_i|,\qquad B=\frac{b}{2-\log 3}.
$$
Write $S_r(A)=\sum_{v_p(A)=r}\log p$ for $r\ge1$ and
$L(A)=\log\operatorname{rad} A$ for the binary log of the product of
the distinct prime divisors.

For every fixed integer $r\ge1$, outside $o(X)$ starts, at $n=\lfloor B\rfloor$,
$$
 \begin{aligned}
 \log A_n &= (1+o(1))B^2,\\
 S_r(A_n)&=\left(\frac9{16}4^{1-r}+o(1)\right)B^2,\\
 L(A_n)&=\left(\frac34+o(1)\right)B^2.
 \end{aligned}                                               \tag{1}
$$
The first two coefficients in the multiplicity law are $9/16$
and $9/64$. Every fixed finite selection of orders works together.
The proof counts large primes in arithmetic progressions and
uses a stopped count of short parity patterns. It requires no
convergence assumption.

Both prime estimates continue as **lower bounds** simultaneously
for every integer
$$
 \lfloor B\rfloor\le n\le
 K_b=\left\lfloor 2^{b/(4(\log b)^2)}\right\rfloor .            \tag{2}
$$
For odd starts that eventually reach one, the equalities (1) hold
at the first odd visit to one, apart from $o(X)$ starts in the
whole sample. For these starts the log of the product of all
distinct primes over the infinite path is also $(3/4+o(1))B^2$.

## What it says

The terms $S_r$ weight a prime once when its exponent in the
whole product equals $r$. In the log of the product itself
its contribution is $r\log p$. The main terms for the
distinct primes and for each fixed exponent are counted
directly. In particular the first does not require exchanging
an infinite sum over $r$ with a limit.

## What it does not give

The large prime mass through the indicated descent time
is compatible with arrival at one. The estimate gives no
upper bound at unbounded dates on one fixed missed path.
The exceptional count at first arrival is absolute in the
original interval, with no relative estimate on a sparse subset.

## What was on file and what is new

L13890 tests the parity of valuations in a single correction
times the start, simultaneously at all returns. L13891 counts
primes occurring once at a common date. Here each valuation
is in the product through a date. Outside the exceptional set,
a prime above $2^{b/(\log b)^2}$ dividing an interior correction
can recur at a later odd date through $K_b$ only if every
intervening gap is two.

## Standing

Author-recorded at tier 0.
[[theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date/_index|L13891]]
supplies the count of large squares in one progression and,
for the first arrival assertion only, the common date by
which almost all convergent starts have visited one.
The short parity counts and the bound on repetitions are
proved directly.

## How to verify

Check that the count at each date applies to any subset of
the state interval. In the count of squares check the size
of the modulus after removing powers of three. In comparing
dates use the first gap different from two. For an exact
multiplicity check both ends of its stretch.

## Roadmap

- [x] Count each fixed positive multiplicity in the product.
- [x] Bound repetitions up to the longer horizon.
- [ ] Independent adversarial verification for tier 1.
- [ ] Control prime growth after descent on a fixed missed path.
