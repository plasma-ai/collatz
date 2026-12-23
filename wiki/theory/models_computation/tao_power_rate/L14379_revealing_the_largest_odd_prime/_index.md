---
name: theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime
desc: |
  Read the full valuations at odd primes in increasing order.
  On each progression of subpower modulus the posterior of a
  component stays close to its limiting law until the largest
  odd prime factor is read. That record usually identifies the
  start. The error is averaged over starts.
tags: []
sources: []
id: L14379
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2u)=u, T(2u+1)=3u+2 on positive integers. Let f be a fixed
  bounded real function with f(Tx)=f(x) off a finite set.
  Its natural mean fbar exists. As X tends to infinity, take
  any positive integers d=X^o(1) and classes c mod d, and
  sample x uniformly in X<x<=2X, x=c mod d. Let Q be the
  largest odd prime dividing x, or 1 if none. For 1<=y<=2X
  let P_y list v_p(x) for every odd prime p<=y, including
  zeros. With M_y=E[f(x) given P_y], the expectation of
  sup_y abs(M_y-fbar [y<Q]-f(x)[y>=Q]) tends to zero.
  With probability 1-o(1) the record through Q identifies x
  uniquely in the octave. For Z=Q and Z=x/Q separately,
  E abs(E[f(x) given Z]-fbar) tends to zero. For any fixed
  countable label F whose atom indicators are such functions
  and whose law through uniform initial intervals converges
  in total variation to a probability mu, the same estimates
  hold with posterior distributions, mu, point masses at F(x)
  and total variation distance. This includes the label by
  intersection of forward orbits. Also, for each fixed a>0,
  summing u_m v_p (f(mp)-fbar) over positive m and primes
  p>=X^a with X<mp<=2X, mp=c mod d and p>b(m) gives o(X/d)
  uniformly for complex weights of modulus at most one and
  arbitrary real cutoffs b(m). [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14132, L14135, L14136]
created: 2026-12-23T00:44:27Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_proof|_proof]]: Smooth along the progression and bound a Fourier expansion
of the mark. A bilinear sum allows a prime cutoff chosen
from the cofactor. Simulate the stopping rule before the
largest factor and identify the input after its revelation.

***

**When odd prime valuations are revealed in order, the posterior
of an orbit component changes from its limiting law to a point
mass at the largest odd prime factor, up to vanishing mean error.**

## Statement

Assume the finite-place rational Subspace Theorem. Use
$T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. A mark is a
fixed bounded real function $f$ with $f(Tx)=f(x)$ except at
finitely many $x$. Its natural mean $\bar f$ exists.

As $X\to\infty$, allow any sequence of integers $d\ge1$ with
$\ln d=o(\ln X)$ and any $0\le c<d$. Both are known.
Draw $x$ uniformly from
$$
 \mathcal X=\{x\in\mathbb N\mid X<x\le2X,\ x\equiv c\bmod d\}.
$$
For $1\le y\le2X$ let $P_y$ list the full valuations $v_p(x)$
at all odd primes $p\le y$, including the zero answers. Let
$Q=Q(x)$ be the largest odd prime divisor of $x$, with $Q=1$
at powers of two. The conditional means $M_y=\mathbb E[f(x)\mid P_y]$
satisfy
$$
 \mathbb E\sup_y\left|M_y-\bar f\,1_{y<Q}-f(x)1_{y\ge Q}\right|
                      \longrightarrow0.                        \tag{1}
$$
With probability $1-o(1)$, $x$ is the only integer in $(X,2X]$
with its record through $Q$. Separately, for $Z=Q$ and $Z=x/Q$,
$$
                \mathbb E|\mathbb E[f(x)\mid Z]-\bar f|
                        \longrightarrow0.                      \tag{2}
$$

Let $F$ be a fixed label in a countable set whose atom indicators
are marks. Suppose its law on uniform integers from one through
$Y$ tends in total variation to a probability $\mu$ as $Y\to\infty$.
Write $d_{\rm TV}$ for half the sum of absolute mass differences.
Then
$$
 \mathbb E\sup_y d_{\rm TV}\big(
  \mathcal L(F(x)\mid P_y),\,1_{y<Q}\mu+1_{y\ge Q}\delta_{F(x)}
                  \big)\longrightarrow0,                       \tag{3}
$$
and $\mathbb E\,d_{\rm TV}(\mathcal L(F(x)\mid Z),\mu)\to0$
for either $Z$ in (2). This includes the label by component,
where two forward orbits are equivalent if they intersect,
allowing unequal times.

The arithmetic estimate used here is that for each fixed $a>0$,
uniformly in complex weights $|u_m|,|v_p|\le1$ and arbitrary
real $b(m)$,
$$
 \sum_{\substack{mp\in\mathcal X,\ m\ge1\\
             p\ {\rm prime},\ p\ge X^a,\ p>b(m)}}
             u_m v_p\big(f(mp)-\bar f\big)=o(X/d).              \tag{4}
$$
One may also impose an upper cutoff depending on $m$ by subtraction.

## What it says

The supremum in (1) includes a cutoff chosen from the answers
so far. The dividing prime $Q$ need not be known in advance.
By (2) the value of $Q$ alone gives vanishing mean improvement
over the constant prediction, as does the cofactor alone.
Together they give $x$. For labels each separate joint law
with $Z$ approaches the product of its actual marginals.

The rule applies even to the indicator of ever visiting five.
Its mean lies strictly between zero and one. Visitors to five
and to $85$ have positive densities and are disjoint, since
$5$ goes to $8$ and $85$ goes to $128$, then both follow
powers of two to the ordinary cycle.

## What it does not give

The estimates average over the answers in the prescribed class.
They give no bound for a single chosen record, for capped
valuations or for an arbitrary order of questions. In (4) the
cofactor can set a threshold. An arbitrary separate subset of
primes for each cofactor is outside the estimate. The limits
do not determine which component masses are positive.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139]]
conditions on one residue with the classes weighted by size.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
compares endpoints and counts of a fixed list of translates on
a prescribed class for moduli supported on fixed odd primes.
Here each prescribed progression may include a growing power
of two. The observations are the increasing lists of valuations
of the original integer. The same estimate controls all their
cutoffs on average.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for largest odd
prime, largest prime factor, prime queries, prime valuations,
cofactor cutoffs, $Q(m)$, posterior, erasure and redrawn
residues. The comparison is with the results above. No outside
literature search was made.

## Standing

Proved, tier 0. The statement and argument come from working
notes on the largest prime and on the extension to each
progression. Two readers (Astra), separate from the original
writers and the card's author, checked those arguments
independently, including the sieve, the cost of the Fourier
expansion and the stopping rule. The card's author derived
(1) to (4) from the stated inputs. The inputs and the two
rounded mark lemmas used in the proof of L14136 are taken as
given. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at zero count offset bounds the cost of short shifts and filling
a progression.
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]
gives mark means, laws and the variance of aligned block means.
The expansion in its proof supplies the sparse observations
used to approximate a mark. Its input is the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem]]
over $\mathbb Q$ at $\infty,2,3$ with dimension and independent
forms fixed at each accuracy. The library checked the statement
against the journal pages. The proof of that theorem is
taken as given.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positive visitor densities for the example at five and
$85$. All three claims are used at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_proof|proof]],
track the common divisor in the large-prime tail. Check that
averaging over adjacent sites transfers the approximation
without a factor of $d$. In (4) remove primality only after
squaring. At a stopping time replace the event of an unseen
largest prime before conditioning.

## Roadmap

The proof controls the conditional laws for increasing full
valuations. A test for convergence would also need information
that rules out positive mass on the other outcomes.
