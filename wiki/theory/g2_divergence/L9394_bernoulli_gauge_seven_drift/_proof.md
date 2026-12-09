---
name: theory/g2_divergence/L9394_bernoulli_gauge_seven_drift/_proof
desc: "A three-clock residue bound forces mismatches with positive frequency, and mismatch times select fresh independent input bits."
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L9394_bernoulli_gauge_seven_drift/_proof

***

**Standing.** Author-recorded proof, tier 0.

All displayed updates preserve $E\in\mathbb Z[1/3]$ because the
chosen parity makes their numerator even in that ring. Put $q=3^j$.
The source and output 2-adic values at a state obey

$$
y+1=\frac7q(x+1)+\frac Eq.
$$

The fresh input parity sequence determines a unique $x\in\mathbb Z_2$:
each length-$L$ parity prefix determines one residue modulo $2^L$,
by successive binary lifting. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The output follows the literal
2-adic branches and the stated coefficient recursion.

## Mismatch frequency

For every integer $j$, including negative $j$,

$$
\kappa_j=v_2(7-3^j)=
\begin{cases}1&j\text{ even},\\2&j\text{ odd}.\end{cases}
$$

This follows modulo eight, where $3^j$ is one or three according
to the parity of $j$. The two orbits agree in parity for $L$
steps exactly when $x=y\bmod2^L$: necessity follows from the
common odd multiplier over $2^L$, and sufficiency follows from
the common residue at each clock. Since

$$
y-x=\frac{(7-q)(x+1)+E}{q},
$$

agreement for $L>\kappa_j$ is either impossible or fixes one
residue of $x$ modulo $2^{L-\kappa_j}$. It therefore fixes that
many initial input parity bits. Conditional on the past, their
probability is at most $\rho^{L-\kappa_j}$, since $\rho>1/2$.
In particular three-clock agreement has probability at most
$\rho$, uniformly over all states.

Divide time into disjoint three-clock blocks and let $I_k$
indicate at least one mismatch in block $k$. Conditional on its
past, $\mathbb E(I_k\mid\mathcal F_{3k})\ge1-\rho$. The
centered differences are bounded, and their conditional exponential
moments satisfy
$\mathbb E(e^{u(I_k-\mathbb E(I_k\mid\mathcal F_{3k}))}
\mid\mathcal F_{3k})\le e^{u^2/8}$.
Iteration and exponential Markov bounds give a summable upper
bound $2e^{-2\epsilon^2N}$ for a deviation of the average by
$\epsilon$. Borel--Cantelli, applied to positive rational
$\epsilon$, shows that the centered averages tend to zero.
Thus

$$
\liminf_{t\to\infty}\frac{M_t}{t}\ge\frac{1-\rho}{3}>0.
$$

The short conditional exponential bound can be obtained by
convexity of the exponential for a variable in an interval of
length one; no assumption of independence between blocks is used.

## Predictable mismatch sampling

Whether clock $t$ is a mismatch is known before $e_t$ is read:
it is exactly the condition $E_t=1\bmod2$. Thus the successive
mismatch clocks are predictable selections of fresh bits.
For each finite past, sum over the possible next selection
clock. Independence of its next bit gives the same
Bernoulli$(\rho)$ law, independently of all previously selected
bits. The selected sequence is therefore iid. It is infinite
by the preceding frequency bound.

At a mismatch $\Delta j=2e_t-1$; otherwise $\Delta j=0$.
The strong law for the selected bits gives

$$
\frac{j_t-j_0}{M_t}\longrightarrow 2\rho-1.
$$

Combining with the frequency bound proves the stated positive
linear drift.

## Boundary of the statement

Excluding initial identity alone would not justify the same
argument for every gauge. For gauge one, the nonidentity state
$(j,E)=(1,1)$ reaches identity $(0,0)$ on the next zero bit.
The positive ordinary pair $(4,1)$ realizes this merger at
$(2,2)$. The gauge-seven residue calculation prevents that
exception; seven is no integral power of three.

The [shared local check](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index.md)
replays all three-bit continuations of 2613 stated rational
states at $\rho=7/10$. It confirms the sharp local value
$7/10$ for agreement. It is a finite consistency check, not
the proof of the almost-sure conclusion.

The level drift gives neither $M_t/t\to1/2$ nor an iid fair
output law. A fixed ordinary integer has no fresh input
randomness conditional on its known seed. No exceptional
ordinary source is excluded by this probability-one statement.
