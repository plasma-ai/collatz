---
name: theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections
desc: |
  Short sets of shifted corrections have nearly full rank
  in every prime field. One family of ratios made from four
  dates at a time works for every power modulus.
tags: []
sources: []
id: L14110
statement: |
  Use positive odd returns 2^g_i x_(i+1)=3x_i+1, x_0=x,
  G_i=sum_(j<i) g_j, D_i=2^G_i (x_i-1)-3^i x. Let V_i
  list the valuations of |D_i| at primes p>=5. All logs
  are binary. Put r=floor(sqrt(N/50)) for large integer N.
  On any m<=2r dates N/8<=i<N with g_i=1 and largest G_i
  at most (1+3/(5r)) times smallest, the V_i have rank at
  least m-2 over each prime field of order <=2^(r/100).
  Their rank is at least m-200 log(6N)-3 over every prime
  field if G_N<2N. Under G_N<2N and more than N/5 such
  unit gaps on [N/8,N) before imposing the ratio, the full
  matrix there has at least 2r-O(log N) unit Smith factors.
  Under the same two hypotheses, in one interval of
  O(sqrt N) dates there are >>sqrt N
  disjoint translates of a bounded pattern i+j=k+l of four
  distinct dates with g=1 for which the valuation matrix at
  primes p>=5 of |D_i D_j/(D_k D_l)| has an integer right
  inverse. These ratios are units at 2 and 3. The pattern may
  depend on the path and N. All constants are absolute.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13895]
created: 2026-12-19T04:05:30Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections/_proof|_proof]]: Choose the truncation after seeing the relation. Use one
determinant to bound the total loss at large primes.

***

**The same collection of ratios is independent modulo every
integer power.** A separate rank estimate holds on each short
group of odd dates.

## Statement

Use the positive odd returns of
[[theory/g2_divergence/L13895_odd_return_square_classes/_index|L13895]],
$$
 2^{g_i}x_{i+1}=3x_i+1,\qquad x_0=x,\qquad
 G_i=\sum_{j<i}g_j,\qquad D_i=2^{G_i}(x_i-1)-3^i x.
$$
Write $V_i=(v_p(|D_i|))_{p\ge5}$ over primes. Every $D_i$ is
odd. In each matrix discard columns zero throughout. Logs are binary.
For all sufficiently large integers $N$ put $r=\lfloor\sqrt{N/50}\rfloor$.

1. Take any $1\le m\le2r$ dates $N/8\le i<N$ with $g_i=1$ and
   $G_{\max}\le(1+3/(5r))G_{\min}$ on those dates. The $V_i$ have
   rank at least $m-2$ over every prime field of order
   $\ell\le2^{r/100}$. If $G_N<2N$, the rank is at least
   $m-200\log(6N)-3$ over **every** prime field.
2. Suppose $G_N<2N$ and more than $N/5$ dates in $[N/8,N)$
   have $g_i=1$. The matrix of all $V_i$ on that interval has
   at least $2r-O(\log N)$ invariant factors equal to one in
   Smith normal form. Equivalently its minimum rank over prime
   fields is at least this large.
3. Under the assumptions of part 2, in one interval of
   $O(\sqrt N)$ dates in $[N/8,N)$ there are $\gg\sqrt N$
   disjoint translates of one bounded pattern $(i,j,k,l)$
   of four distinct unit-gap dates with $i+j=k+l$ such that
   the rows
   $$
           V_i+V_j-V_k-V_l
   $$
   form a matrix with an integer right inverse. The associated
   ratios $|D_iD_j/(D_kD_l)|$ are units at two and three.
   For every integer $q\ge2$ a product of integer powers of
   these ratios is a rational $q$th power exactly when each
   exponent is divisible by $q$.

All constants are absolute. The shape in part 3 is chosen for
the given path and horizon. The same translates then work for
all $q$.

## What would contradict this

The gap bounds of part 2 follow from $x_0,\ldots,x_N\ge7$ and
$N\ge1152+288\log x$ by L13895. They hold eventually for any
fixed start missing one, including on an additional cycle.
After reaching one all late rows equal the valuations of $x$.

## Roadmap

It would suffice on each putative miss to find, for
arbitrarily large $N$, even one group as in part 1 and one
prime $\ell\le2^{r/100}$ with **three independent relations**
over that field on the raw rows. The dates and prime could
change with $N$. With unrestricted primes a nullity greater
than $200\log(6N)+3$ would suffice. No such upper bound on
rank follows here.

L13895 gives a stronger numerical rank bound for squares
alone. [[theory/g2_divergence/L13900_integral_visitor_records/_index|L13900]]
varies the sources at a common target. Here the starting integer
is fixed and the dates vary. The prime valuations concern the
shifted corrections $D_i$. They need not describe the factors of
the odd entries $x_i$.
