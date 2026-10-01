---
name: library/levin_peres_wilmer_2009_markov_chains_mixing_times/theorem_5_2
desc: |
  Theorem 5.2: a coupling that remains together after meeting bounds total variation by its meeting-time tail.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T08:30:44Z
---

# library/levin_peres_wilmer_2009_markov_chains_mixing_times/theorem_5_2

***

Source: [[library/levin_peres_wilmer_2009_markov_chains_mixing_times/_index|Levin, Peres, and Wilmer,
first edition]], Section 5.2, printed p. 64 (PDF p. 81 in the inspected
388-page electronic copy), equations (5.2)-(5.4).

Read status: **claims checked**. The statement and the surrounding definitions
were checked against this page. The following is a restatement with notation
expanded; no independent proof verification or Collatz application is claimed.

## Statement

In the source's finite-state setting, fix an irreducible transition matrix
$P$ on a finite state space $\Omega$. Let $(X_t,Y_t)_{t\geq0}$ be a coupling
of Markov chains with transition matrix $P$, starting from $X_0=x$ and
$Y_0=y$, for $x,y\in\Omega$. Here each coordinate process is a Markov
chain with transition matrix $P$; the joint process is not additionally
required to be a Markov chain. Assume the coupling remains together once
it meets: for all nonnegative integer times $s\leq t$,
$X_s=Y_s$ implies $X_t=Y_t$. Define

$$
\tau_{\mathrm{couple}}=\inf\{t\geq0:X_t=Y_t\},
$$

with value $\infty$ when no meeting occurs. For every nonnegative integer
$t$,

$$
\left\|P^t(x,\cdot)-P^t(y,\cdot)\right\|_{\mathrm{TV}}
\leq \mathbb P_{x,y}(\tau_{\mathrm{couple}}>t).
$$

Here $\mathbb P_{x,y}$ is the coupling law with those fixed starts, and total
variation on $\Omega$ is
$\|\mu-\nu\|_{\mathrm{TV}}=\frac12\sum_{z\in\Omega}|\mu(z)-\nu(z)|$.
The source's section fixes irreducibility; it does not impose aperiodicity in
this theorem. No quantitative tail estimate is part of the conclusion.

## Proof pointer and possible use

The source proof is on the same page. It invokes Proposition 4.7 for the
coupling at time $t$, then uses the remain-together property to identify
noncoincidence at time $t$ with failure to meet by time $t$. This paragraph
identifies the proof dependency; it is not a verification record.

For an explicitly justified finite-state stochastic model of residue or carry
information, this result reduces a comparison of distributions to a coupling
construction and a meeting-time bound. It supplies neither the transition law
of a deterministic Collatz orbit nor a uniform estimate over increasing
residue precision. Those obligations remain outside this source result.
