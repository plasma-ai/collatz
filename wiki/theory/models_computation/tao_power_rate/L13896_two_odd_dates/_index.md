---
name: theory/models_computation/tao_power_rate/L13896_two_odd_dates
desc: |
  At two fixed odd returns the prime exponents modulo
  two of a product of corrections have entropy per
  input bit tending to the density missing one. On a
  common missed path compare two fixed arrivals over
  a growing interval of return dates.
tags: []
sources: []
id: L13896
statement: |
  Use positive odd returns x_0=x, g_i=v_2(3x_i+1),
  x_(i+1)=(3x_i+1)/2^g_i, G_i=sum_(l<i) g_l and
  D_i(x)=2^G_i (x_i-1)-3^i x. Logs are binary. K(d)
  multiplies primes above three with odd valuation in |d|.
  Write theta=log 3 and let delta be the natural density of
  positive integers missing one. For x uniform odd in (X,2X],
  X=2^b, b integral tending to infinity, take positive integers
  a with sqrt(b)=o(a) and a=o(b). Set t=ceil(b/(2-theta))+a,
  s=t+a, Y=K(D_t(x)D_s(x)). Then H(Y)/b tends to delta for
  Shannon entropy H in bits. For every sequence of sets of
  positive integers containing one with size o(X/sqrt(b)),
  the probability that Y lies in the set tends to 1-delta.
  If delta>0, the entropy of Y conditional on missing one
  is b-o(b) bits.
  Full convergence is equivalent to liminf H(Y)/b=0.
  Separately let a fixed odd z miss one, with odd returns z_i.
  For distinct odd u,v prime to three with chosen visits to z at
  odd counts n_u,n_v and halving counts h_u,h_v, put
  R_i=K(D_(n_u+i)(u)D_(n_v+i)(v)), G=max(h_u,h_v).
  For every fixed epsilon>0 and all sufficiently large i,
  uniformly for j>i and visits with 2G+(theta-1)j<=(1-epsilon)i,
  R_i=R_j iff all gaps from z_i through the departure from
  z_(j-1) equal two.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13817]
created: 2026-12-15T14:48:03Z
updated: 2026-12-15T15:14:55Z
---

# theory/models_computation/tao_power_rate/L13896_two_odd_dates

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13896_two_odd_dates/_proof|_proof]]: Split the square of the difference of two diagonal
products between two integer factors. Compare their
divisibility at two and three with their size. Count
starts by the site and clocks at a tilted minimum.

***

**Two corrections retain almost every input bit on the part
of the sample missing one.**

## Statement

Use the positive shortcut $T$ with $T(2v)=v$, $T(2v+1)=3v+2$.
For odd $x>0$ write
$$
 x_0=x,\qquad g_i=v_2(3x_i+1),\qquad x_{i+1}=(3x_i+1)/2^{g_i},
 \qquad G_i=\sum_{l<i}g_l.
$$
At odd return $i$ put
$$
 D_i(x)=2^{G_i}(x_i-1)-3^i x,\qquad
 K(d)=\prod_{\substack{p>3\ {\rm prime}\\v_p(|d|)\ {\rm odd}}}p
 \quad(d\ne0).
$$
Each $D_i$ is odd. All logs are binary and $\theta=\log 3$.

1. Let $\delta$ be the natural density of positive integers never
   reaching one. For positive integers $b$ tending to infinity
   put $X=2^b$ and sample $x$ uniformly among odd integers in
   $(X,2X]$. Choose any positive integers $a=a(b)$ with
   $\sqrt b=o(a)$ and $a=o(b)$, for instance $\lceil b^{2/3}\rceil$.
   Put
   $$
    t=\lceil b/(2-\theta)\rceil+a,\qquad s=t+a,\qquad
    Y=K(D_t(x)D_s(x)).
   $$
   With $H$ the Shannon entropy in bits, for every sequence of
   sets $A_b$ of positive integers containing one with
   $|A_b|=o(X/\sqrt b)$,
   $$
        H(Y)/b\longrightarrow\delta,\qquad
        \Pr(Y\in A_b)\longrightarrow1-\delta.                    \tag{1}
   $$
   If $\delta>0$, the entropy of $Y$ conditional on missing one
   is $b-o(b)$. Full convergence is equivalent to
   $\liminf H(Y)/b=0$.
2. Fix an odd $z$ missing one. Take distinct positive odd starts
   $u,v$ prime to three with visits to $z$ at odd counts $n_u,n_v$
   and halving counts $h_u,h_v$. Put
   $$
     G=\max(h_u,h_v),\qquad R_i=K(D_{n_u+i}(u)D_{n_v+i}(v)).
   $$
   Fix $\epsilon>0$. For all sufficiently large $i$ depending
   only on $z,\epsilon$, uniformly over these visits and $j>i$
   with
   $$
                       2G+(\theta-1)j\le(1-\epsilon)i,            \tag{2}
   $$
   $R_i=R_j$ holds exactly when every gap from $z_i$ to $z_j$
   equals two. In particular fixed visits allow any fixed upper
   bound on $j/i$ strictly below $1/(\theta-1)$.

## What it says

For (1) the two observations are common to the whole octave.
The sets can be chosen after computing every value. Once a start
has reached one, $D_i=-3^i x$ at every subsequent odd return,
so the product at two such dates gives $Y=1$.

In the second assertion, equality is a relation on four entries,
two starts at two sites on the same future path. A gap of two
triples both corrections. A nonempty run of those gaps strictly
decreases $z_i-1$ on a miss, so even a return to the same site on
another cycle cannot give equality in the indicated range.

## What it does not give

There is no upper bound here forcing sublinear entropy on any
subsequence. Two starts sharing every later site can still have
different records. The comparison of four entries does not
establish independence of every collection of entries.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_index|L13890]]
bounds the product of primes to odd exponent for one correction
times the start, simultaneously over dates.
[[theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date/_index|L13891]]
counts simple primes at one date.
[[theory/g2_divergence/L13895_odd_return_square_classes/_index|L13895]]
bounds the rank on one fixed path. Here the two starting factors
cancel modulo squares. The argument bounds collisions across
different inputs and gives the entropy of this single product.

## Standing

Author-recorded at tier 0.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the limiting law of the first tilted minimum and the density
of an invariant set.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
localizes first hits of a fixed site to a window of order $\sqrt b$
up to arbitrarily small probability. The second assertion uses
only elementary arithmetic.

## How to verify

For (5), check the restriction to the uniform odd octave separately
for the uniform sample through $2X$ and the harmonic sample on
$(X,3X]$. Truncate the minimum sites and then the delays for each
site. The summed approximation error tends to zero. The discarded
tails need only be arbitrarily small at fixed cutoffs.

For (6), check which root has the higher valuation at two. If it
is $P$, clear its denominator by $3^D$ for both inequalities.
If it is $Q$, use $P-4bc$ for the first inequality. For the second
add $2(b+c)U$ and check positivity, the extra $d$ powers of two
and the denominator bound $\max(3^D,3^m)$.

## Roadmap

The [[theory/models_computation/tao_power_rate/L13896_two_odd_dates/_proof|proof]]
gives the entropy and list limits and the comparison on a fixed path.
To prove convergence it remains to force $H(Y)=o(b)$ along some
subsequence. The collision bound alone gives no such upper bound.
