---
name: theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date
desc: |
  At one common odd return the primes occurring once
  in the shifted correction give the full exponent
  at every small shift except the endpoint, for almost
  all starts. At shift one their product distinguishes
  visits, other cycles and escape. A short prime range
  gives a Poisson test. Neither test evaluates the
  density of visits.
tags: []
sources: []
id: L13891
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2.
  For positive odd x put x_0=x, g_j=v_2(3x_j+1),
  x_(j+1)=(3x_j+1)/2^(g_j), G_i=sum_(0<=j<i) g_j.
  For i>=1 and integral a set
  C_i=sum_(0<=j<i) 3^(i-1-j) 2^(G_j) and
  D_i(a)=C_i-2^(G_i) a=2^(G_i) (x_i-a)-3^i x,
  which is odd and nonzero. Let P_i(a) be the product
  of primes dividing |D_i(a)| exactly once and not
  dividing 3x, with empty product one. P_i(x_i)=1.
  If P_i(1)>=(9/20)3^i x then x_i lies on a cycle
  missing one.
  For positive integers b tending to infinity let
  X=2^b, beta=log_2(4/3), n=ceil(b/beta+b^(2/3))
  and take x uniform on the odd integers in [1,X].
  For every prescribed positive integer H=H(b) with
  log H=o(b), outside o(X) odd starts,
  G_n=2n+O(b^(2/3)), log_2 x_n=O(b^(2/3)),
  x_n=1 iff x ever visits one, and simultaneously
  P_n(a)=X^(2/beta+o(1)) uniformly for all integers
  a with |a|<=H and a != x_n.
  Write rho, delta_c, delta_e for the natural densities
  among positive integers of visiting one, entering
  a cycle missing one, and escaping to infinity.
  They exist and sum to one.
  For P=P_n(1) the events P=1, P>3^n x, X<P<3^n x
  agree with these outcomes respectively outside o(X)
  odd starts. Their probabilities tend to rho, delta_c,
  delta_e respectively. Each density is positive iff
  its outcome occurs. The law of (log_2 P)/b tends
  weakly to masses rho at 0 and 1-rho at 2/beta.
  For K_b the number of primes p dividing P with
  b<p<=b^2, the limiting law is the mixture of unit
  mass at zero and Poisson(ln 2) with weights rho and
  1-rho. Pr(K_b>0) tends to (1-rho)/2. For each fixed
  0<c<2/beta, Pr(P>X^c) tends to 1-rho. A zero lower
  limit for either probability is equivalent to all
  positive integers reaching one.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13778, L13790, L13889]
created: 2026-12-15T12:45:48Z
updated: 2026-12-15T12:45:48Z
---

# theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date/_proof|_proof]]: Stop the walk with its odd count retained. Group
starts by duration and endpoint. A determinant with
five columns controls large square divisors in each
progression. For the short prime range translate the
start and keep the duration and endpoint fixed.

***

**At one common odd return, the product of simple
prime factors at shift one separates visits to one,
other cycles and escape for almost all starts.**

## Statement

Use the shortcut $T(2u)=u$, $T(2u+1)=3u+2$ on positive
integers. Let $\nu_p$ count factors of the prime $p$.
For odd $x>0$ put $x_0=x$ and
$$
 g_j=\nu_2(3x_j+1),\qquad x_{j+1}=(3x_j+1)2^{-g_j},
 \qquad G_i=\sum_{0\le j<i}g_j .
$$
Thus $x_i=T^{G_i}x$ and $G_0=0$. For $i\ge1$ and
any integer shift $a$ put
$$
 \begin{aligned}
 C_i&=\sum_{0\le j<i}3^{i-1-j}2^{G_j},\\
 D_i(a)&=C_i-2^{G_i}a=2^{G_i}(x_i-a)-3^i x,\\
 P_i(a)&=\prod_{\substack{p\parallel D_i(a)\\p\nmid 3x}}p .
 \end{aligned}
$$
The correction $D_i(a)$ is odd and nonzero. The product
uses primes occurring exactly once in its absolute value.
An empty product is one. Always $P_i(x_i)=1$. For every
such $x,i$ we have the pointwise implication
$$
 P_i(1)\ge\tfrac9{20}3^i x
 \quad\Longrightarrow\quad
 x_i\text{ lies on a cycle missing one}.                      \tag{1}
$$

### Simultaneous shifts

Let $b$ tend to infinity through positive integers. Set
$$
 X=2^b,\qquad \theta=\log_2 3,\qquad
 \beta=2-\theta=\log_2(4/3),\qquad
 n=\lceil b/\beta+b^{2/3}\rceil .
$$
Take $x$ uniform on the odd integers in $[1,X]$.
For each prescribed sequence of positive integers
$H=H(b)$ with $\log H=o(b)$, outside $o(X)$ odd starts
all of the following hold.
$$
 \begin{aligned}
 G_n&=2n+O(b^{2/3}),\qquad \log_2 x_n=O(b^{2/3}),\\
 x_n=1&\quad\Longleftrightarrow\quad x\text{ ever visits one},\\
 P_n(a)&=X^{2/\beta+o(1)}
           \qquad (|a|\le H,\ a\ne x_n).
 \end{aligned}                                                \tag{2}
$$
The last error tends to zero uniformly over the
retained starts and all indicated integer shifts.

### The shift one

Write $\rho,\delta_c,\delta_e$ for the natural densities
among positive integers of the outcomes in the middle
column below. These densities exist and sum to one.
Each is positive exactly when its outcome occurs.
For $P=P_n(1)$ the events in the first column agree
with the corresponding outcomes outside $o(X)$ odd
starts. The last column gives their limiting probabilities.
$$
 \begin{array}{clc}
 P=1       & \text{visit one}                  & \rho\\
 P>3^n x   & \text{enter a cycle missing one}    & \delta_c\\
 X<P<3^n x & \text{escape to infinity}          & \delta_e
 \end{array}                                                  \tag{3}
$$
Count the primes in a smaller range by
$$
       K_b=\#\{p\text{ prime}: b<p\le b^2,\ p\mid P\}.
$$
With $\Delta_t$ denoting unit mass at $t$, the following
are weak limits.
$$
 \begin{aligned}
 \frac{\log_2 P}{b}
   &\ \Longrightarrow\ \rho\Delta_0+(1-\rho)\Delta_{2/\beta},\\
 K_b&\ \Longrightarrow\ \rho\Delta_0+
                        (1-\rho)\operatorname{Poisson}(\ln 2).
 \end{aligned}                                                \tag{4}
$$
For each fixed $0<c<2/\beta$,
$$
 \Pr(P>X^c)\longrightarrow 1-\rho,\qquad
 \Pr(K_b>0)\longrightarrow (1-\rho)/2 .                        \tag{5}
$$
For either probability a zero lower limit is equivalent
to every positive integer reaching one.

## What it says

Even one exceptional orbit would force a positive
limiting fraction of starts with a prime of $P$ in
$(b,b^2]$. The full product also distinguishes the
two ways to miss one. A zero lower limit in the
second or third row of (3) rules out the corresponding
outcome everywhere.

## What it does not give

Neither lower limit in (5) is shown to vanish.
Every nonpositive shift in the range of (2) gives
the full exponent even on the retained visitors.
The classification in (3) allows exceptions at each
height. For a single start the proof does not deduce
a visit from $P=1$ or escape from $X<P<3^n x$.

## Comparison

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
detects orbit outcomes from the odd count at a fixed
number of shortcut steps. Here the count is fixed.
Keeping the elapsed time and the endpoint gives an
arithmetic progression for the correction. Controlling
its square divisors gives (2). The short prime test
uses agreement of those same two quantities under
translation of the start.

## Standing

Proved, tier 0. Working arguments gave the common
date and the five-column determinant. Two mathematical
readers (GPT-6) checked those arguments. One reader
was distinct from both their writer and the author
of this card. The other wrote this card and derived
the three outcomes and the Poisson test. The proof
here derives (1)–(5) using the inputs below.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]]
part (b1) bounds failure to meet at equal time and
count for a pair a fixed distance apart.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
parts (a) and (b) give invariant densities and positive
mass at each fertile head.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
supplies the stopped coupling in (3) of its proof,
including the count at the common state.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product over distinct odd departures above
one by $29/20$. Its finite calculations are used through
that result.

## How to verify

Check the first odd site at or after the stopping
comparison.
In the determinant check the three valuation bounds
and the common denominator of the quadratic graph.
Count the progression before restricting to actual
orbits. Compare the logarithmic loss on each cycle
with its excess duration. For the short prime range,
take moments before transferring bounded events back
to the original starts.

## Roadmap

- [x] Prove the simultaneous exponent and the three outcomes.
- [x] Give a convergence criterion using only primes in $(b,b^2]$.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine whether $\liminf_b\Pr(K_b>0)=0$.
