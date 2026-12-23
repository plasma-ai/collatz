---
name: theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc
desc: |
  For any reduced rational base p/q with p>q>=2, a real orbit
  starting at magnitude at least one needs initial magnitude
  q^(N-o(N)) or larger to stay in a fixed centered arc below the
  Thue-Morse threshold for N observations. The exponent is sharp
  even with a fixed number of exceptions.
tags: []
sources:
- Evertse, On sums of S-units and linear recurrences, Compositio Mathematica 53 (1984), 225-244, Corollary 1.
id: L14404
statement: |
  Fix coprime integers p>q>=2, rho=p/q and s=q/p. Let t_j be the
  parity of the binary digit sum of j, H=(1-s) sum_(j>=1) t_j s^(j-1),
  and fix 0<=a<H. Write A_i(eta)=p dist(eta rho^i,Z) for real eta
  and integers i>=0. Use Evertse (1984), Corollary 1, through L13511(a).
  For every integer K>=0 and epsilon>0 there exists C depending only
  on p,q,a,K,epsilon such that for every real |eta|>=1 and integer
  N>=1 with at most K indices 0<=i<N satisfying A_i(eta)>a,
  N<=(1+epsilon) log_q |eta|+C. The leading coefficient one is sharp
  even for K=0. For each fixed nonzero real eta and every real
  B>1+log_q rho, the count of A_i(eta)>a in [n,floor(Bn)) tends to
  infinity as the integer n tends to infinity. The count in [0,N)
  divided by ln N tends to infinity. [map: real multiplication by p/q]
status: proved
tier: 0
depends_on: [L13511]
created: 2026-12-23T02:48:08Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc/_proof|_proof]]: Decode signs of the rounding errors into periodic pieces.
One common lag gives a positive integer chain with only
boundedly many nonzero defects, including all joins.

***

**Allowing a fixed number of exceptions leaves the sharp leading
coefficient of the initial height unchanged.**

## Statement

Fix coprime integers $p>q\ge2$ and put $\rho=p/q$, $s=q/p$.
Let $t_j$ be the parity of the sum of the binary digits of $j$.
For real $\eta$ write
$$
 H=(1-s)\sum_{j\ge1}t_j s^{j-1},\qquad
 A_i(\eta)=p\operatorname{dist}(\eta\rho^i,\mathbb Z)
 \quad(i\ge0).
$$
Fix $0\le a<H$. Count an exception at each $i$ with $A_i(\eta)>a$.
Use Evertse (1984), Corollary 1, through L13511(a).

For every integer $K\ge0$ and every $\epsilon>0$, if at most $K$
exceptions occur at $0\le i<N$, then
$$
 N\le (1+\epsilon)\log_q|\eta|+O_{p,q,a,K,\epsilon}(1) .       \tag{1}
$$
This holds uniformly over real $|\eta|\ge1$ and integers $N\ge1$.
The limiting coefficient one is sharp even for $K=0$.

For each fixed real $\eta\ne0$ and every $B>1+\log_q\rho$,
the number of exceptions in $[n,\lfloor Bn\rfloor)$ tends to
infinity as the integer $n$ tends to infinity. In particular,
$$
 \frac{\#\{0\le i<N:A_i(\eta)>a\}}{\ln N}\longrightarrow\infty . \tag{2}
$$

## What it says

Even when the real start varies with $N$, (1) requires
$\log_2|\eta|\ge N\log_2 q-o(N)$ for fixed $p,q,a,K$.
The coefficients are $3,7,11$ for $9/8,243/128,2187/2048$,
respectively. All three bases have $\log_q\rho<1$, so the
fixed-start conclusion applies to every late interval $[n,2n)$.

The closest integers may fail the exact recurrence
$qM_{i+1}=pM_i$ many times even inside the arc. Their errors in
this recurrence have bounded periods on a bounded number of
pieces. Taking differences at one fixed lag leaves only a
bounded number of errors across the whole observation interval.
This allows a single use of the initial height in (1).

## What it does not give

The proof gives no effective constant in (1), uniformity for
growing $K$ or sharp duration at $a=H$. Even $H$ is less than
the normalized radius one in
[[theory/g2_divergence/L11548_nearest_integer_dictionary/_index|L11548]],
which relates the larger arc to positive integer paths.
At $9/8$ this leaves the question of infinite concatenations of
$110$ and $101$ undecided by (1).

## What was on file and what is new

[[../library/dubickas_2006_distance_rational_power_nearest_integer/_index|Theorem 3 of Dubickas (2006)]]
gives the lower bound $H/p$ for the limsup of the unscaled
distances for each nonzero start. At
$9/8$ this is $B_D$ in L13722(d), L13746(b) and
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753(a3)]].
Those results give exceedances above $B_D$ by shrinking margins.
The sign comparison, pairing and lag differences also occur
in the proof of L13753(a3). A logarithmic first-exit bound
at $H/9$ for $9/8$ is reported for
[Theorem 1 of rStation preprint 409](https://rstation.ai/problems/collatz/papers/409).
That report is background only. Its coefficient and treatment
of exceptions have not been checked here.

L13511(c) counts distances at least a fixed positive radius
up to $1/(2(p+q))$ along decreasing powers. Applying its
chain lemma directly to nearest
integers works for $a<1/(1+s)$, where $(1+s)a<1$ forces
every transition inside the arc to be exact. The proof here
handles the larger range up to every fixed $a<H$ by applying
the lemma to differences. This gives the sharp coefficient
across all exceptions without restarting at each one.
The hypotheses of L14151 and L14201 concern parity words on
distinct shortcut inputs. The rounded values here need not be
such inputs. No separate literature search was made here.

## Standing

Proved, tier 0, on the stated input. The sharp bound for the
three displayed ratios comes from a working argument on
centered arcs. Two readers (Astra), distinct from the card
author, checked that argument. One supplied the fixed-lag
reduction for general $p/q$. No independence from the writers
of the original argument is assumed. The [proof](_proof.md)
derives the sign comparison, finite decomposition, reduction
to a single chain and count on growing intervals. It takes
the chain lemma as stated.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511(a)]]
at tier 0 bounds the length of a positive integer chain with
numerator $p$, denominator $q$, defects bounded by $p+q$ and
a fixed bound on their nonzero count. Its use of
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse (1984), Corollary 1]]
at the primes dividing $pq$ supplies the ineffective constant
in (1). The library records the statement as checked and the
proof as unverified. The other citations are comparisons.

## How to verify

Check the last sign of a matching block when there is no
further good observation. At each decoding step check the
parities of the equal pairs and the periods of the discarded
pieces. Then count lag comparisons across their boundaries
and check positivity before using the chain lemma.

## Roadmap

At equality the argument loses the fixed bound on decoding
depth. For the connection between the three bases and
shortcut paths, the
[[research/g2_original_source_carry/original_arithmetic/rational_base|rational-base comparison]]
gives the required larger radius and the residue restrictions
on the integer coordinates.
