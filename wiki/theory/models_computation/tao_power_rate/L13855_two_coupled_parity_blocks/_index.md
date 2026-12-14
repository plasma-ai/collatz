---
name: theory/models_computation/tao_power_rate/L13855_two_coupled_parity_blocks
desc: |
  Two parity blocks with the same index give ordinary
  starts that stay above their initial value. In every
  large octave, exponentially many distinct outputs
  exceed the initial value to the power 1.59556625
  at one common time. The starts grow with the octave.
tags: []
sources: []
id: L13855
statement: |
  Assume the finite-place rational Subspace Theorem.
  On positive integers use T(2k)=k, T(2k+1)=3k+2.
  Use binary logs. Fix 1/log 3<p<1 and put a=p log 3,
  h=H_2(p). Fix 0<lambda<h/(2-h). For integers N
  tending to infinity put L=floor(lambda N), t=N+L.
  There are at least 2^(ht-L-o(N)) integers x in
  [2^N,2^(N+1)) with pairwise distinct T^t x such
  that T^u x>x for every 1<=u<=t and
  log T^t x>=N+(a-1)t-o(N) uniformly on the family.
  For every fixed xi<1+(a-1)(1+lambda) and
  0<zeta<h-(1-h)lambda, at least 2^(zeta N) such
  starts satisfy T^t x>x^xi for all sufficiently large N.
  This includes p=40/41, lambda=0.09017195,
  xi=1.59556625 and zeta=0.09017196.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13840, L13854]
created: 2026-12-14T00:02:48Z
updated: 2026-12-14T00:06:10Z
---

# theory/models_computation/tao_power_rate/L13855_two_coupled_parity_blocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13855_two_coupled_parity_blocks/_proof|_proof]]: Match two words on a common index. Extend the
second word by coupling low bits while preserving
both marginal laws. A final independent pairing
given the index recovers the count.

***

**One time works for exponentially many distinct
terminals.** Each trajectory stays strictly above
its own start through that time.

## Statement

Use $T(2k)=k$, $T(2k+1)=3k+2$ on positive integers.
Use binary logs and entropies. Put $\theta=\log 3$.
Fix $1/\theta<p<1$ and set
$$
 a=p\theta,\qquad h=H_2(p)=-p\log p-(1-p)\log(1-p).
$$
Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Fix $0<\lambda<h/(2-h)$. For integers $N$ tending
to infinity put $L=\lfloor\lambda N\rfloor$, $t=N+L$.
There are sets $\mathcal X_N$ of integers in
$[2^N,2^{N+1})$ on which $T^t$ is injective, with
$$
 \boxed{\log|\mathcal X_N|\ge ht-L-o(N).}                    \tag{1}
$$
Uniformly for $x\in\mathcal X_N$,
$$
 \begin{aligned}
       T^u x&>x\qquad(1\le u\le t),\\
  \log T^t x&\ge N+(a-1)t-o(N).
 \end{aligned}                                                \tag{2}
$$

## What it says

For every fixed
$$
 \xi<1+(a-1)(1+\lambda),\qquad
 0<\zeta<h-(1-h)\lambda,
$$
at least $2^{\zeta N}$ such starts satisfy $T^t x>x^\xi$
for all sufficiently large $N$. In particular take
$$
 p=40/41,\quad \lambda=0.09017195,\quad
 \xi=1.59556625,\quad \zeta=0.09017196.                       \tag{3}
$$
The power in (3) exceeds $\theta$, the exponent
obtained from $T^N(2^N-1)=3^N-1$.

## What it does not give

The count in (1) is a lower bound. The argument gives
no upper bound of the same order for all starts meeting
(2). The starts grow with $N$. Even changing $T5$ to
five would leave every trajectory in (2) unchanged
through $t$ for large $N$.

## Comparison

[[theory/models_computation/tao_power_rate/L13853_high_excursions_in_odd_progressions/_index|L13853]]
allows arbitrary odd steps in a progression and
approximates a prescribed word. Here the bias of
the extra parities contributes to the count. The
result gives explicit exponents in a full octave.

## Standing

Proved, tier 0, recorded by Plasma AI. A working text
gave the iteration and the survival bound. An independent
source reader (Astra) checked the iteration and
obtained (1) by pairing independently at the last
index. The reader was distinct from the writer and
the author of this card. A second
working text reached the same count and height rates
by keeping part of a reference suffix hidden. It
supplied the choice of $p,\lambda,\xi$ in (3).
The proof here derives the iteration, the count and
the numerical bounds. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13854_delayed_binary_reading/_index|L13854]]
gives the entropy of the index read from the first
block. [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]]
gives the joint entropy of two windows on the second
block's endpoint. Both use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
here with places infinity, two and three. Its library
status is claims checked. The threshold in $N$ is
ineffective.

## How to verify

Check compatibility for every pair sharing the index.
Check that the high window costs only $o(N)$ bits given
that index and the odd count. Follow each marginal
through the coupling, then count how many surviving
starts can share a terminal.

## Roadmap

- [x] Count distinct terminals on trajectories above their starts.
- [ ] Independent adversarial verification for tier 1.
