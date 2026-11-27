---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/bernoulli_limits
title: "Bernoulli drift and its ordinary-source boundary"
desc: "Gauge seven has positive linear drift under iid biased input; transient merger, rational denominators and correlated return tapes mark the exact limits of that model."
tags: []
sources: []
created: 2026-10-28T10:18:00Z
updated: 2026-10-28T14:06:10Z
---

# Bernoulli drift and its ordinary-source boundary

***

[[theory/g2_divergence/L9394_bernoulli_gauge_seven_drift/_index|L9394 proves a positive linear drift theorem]]
for the gauge-seven formal chain when input parity bits are
independent Bernoulli$(\rho)$ with $1/2<\rho<1$. If $M_t$
counts mismatches, then almost surely

$$
\liminf\frac{M_t}t\ge\frac{1-\rho}{3},\qquad
\frac{j_t-j_0}{M_t}\longrightarrow2\rho-1,\qquad
\liminf\frac{j_t}t
 \ge\frac{(2\rho-1)(1-\rho)}3>0.
$$

This repairs two distinct possible errors. The mismatch
frequency is proved by the bounded order
$v_2(7-3^j)\le2$, not inferred from simulation. Mismatch
clocks are predictable and select fresh independent bits,
which justifies the embedded-walk law.

## Merger and denominator controls

For gauge one, the nonidentity state $(j,E)=(1,1)$ on a
zero input reaches identity $(0,0)$. The actual pair $(4,1)$
merges at $(2,2)$. Even a pole start can merge:
$(j,E)=(1,0)$ on input $00$ and output $01$, realized by
$(8,2)$, reaches identity. Merely excluding initial identity
is therefore insufficient for an all-gauge drift statement.

Positive level does not by itself make a general
$E\in\mathbb Z[1/3]$ integral. At $(j,E)=(6,1/3)$, input
zero gives $(5,-10/3)$. Once $j$ stays nonnegative, however,
each input one raises a negative ternary valuation of $E$
by one, and each input zero leaves it unchanged. Infinitely
many input ones clear any finite denominator. For a chain
starting at a pole, induction already gives
$v_3(E)\ge\min(j,0)$ whenever $E\ne0$.

These qualifications permit the use of
[[theory/g2_divergence/L9388_fixed_gauge_return_reset/_index|L9388's positive cone and integral strip recurrences]]
on the eventual tail of the Bernoulli chain. Since $j$
tends to infinity, an eventual pole with $3^j>7$ has only a
finite common-odd wait almost surely. Its first common zero
enters the cone, forbidding another pole while $3^j\ge7$.
Thus only finitely many pole clocks occur almost surely.
After denominator clearance, cofinal positive-to-negative
strip crossings would force cofinally $j\le4$, also
contradicting the drift.

## No ordinary-source conclusion

The asserted probability law is not a law on the future of
one fixed positive integer conditional on knowing that
integer. Once its finite seed is fixed, all its parity bits
are determined. A set of formal tapes of measure zero can
still contain every ordinary candidate relevant to the
target. No typicality premise for a least divergent H2
original has been supplied.

The sharper empirical statements $M_t/t\to1/2$ and output
odd density $1/2$ are unproved here. An iid fair output law
is already false for biased input: its first-bit probability
is $\rho$ or $1-\rho$. More generally, a unit affine map
permutes the length-$N$ residue cylinders, so its output
prefix Shannon entropy is $N h(\rho)$. This does not rule
out an asymptotic output frequency one-half; frequency and
an iid law are different claims.

The fixed-offset family $y=x-1$ also refutes an extension of the
positive-drift conclusion to every fixed ordinary displacement.
Input $1100$ yields output $0101$, and the two fourth values
are both $(9x+5)/16$. All $x=16k+3$ are literal proper integer
instances. The formal Bernoulli cylinder has positive mass
$\rho^2(1-\rho)^2$ and thereafter has zero net odd-count drift.
In gauge seven, this family instead has initial
$E_0=-6x-7$, depending on the whole source. It is not a fixed
rational coefficient state independent of fresh bits, so L9394
does not apply to it. These particular originals descend at clock
four and do not refute a whole-minimum premise.

## Selected density and the exact ledger

Let $M(t)$ count mismatches, $f=M(t)/t$, $\rho_x=q_x(t)/t$,
and, when $M(t)>0$, let $\rho_\mu$ be the source odd fraction
at those mismatch clocks. For both comparison counts starting at zero,

$$
q_x(t)-q_y(t)=(2\rho_\mu-1)M(t),\qquad
\frac{q_y(t)}t=\rho_x-(2\rho_\mu-1)f.
$$

Bounded absolute level at return times with $M\to\infty$ requires
$\rho_\mu=1/2+O(1/M)$. Cofinal sublinear positive loss only requires
$(2\rho_\mu-1)^+f\to0$; persistent selection of more source zeros
than ones is allowed. A budget average inferred from $1/f-1$
must also account for the terminal incomplete agreement run.

Replacing $\rho_\mu$ by $\rho_x$ is an additional selection
hypothesis. The paired words
$0101101101100101111/0111110110111010100$ have both densities
$12/19$, mismatch fraction $12/19$, and selected source density
$1/2$. They refute that unrestricted substitution. They are a
block/formal control, not an ordinary divergent counterexample.

For one divergent positive integer orbit, the harmonic-product
argument of
[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383]]
gives $q(t)\ge t\log_3 2-O(\log(t+1))$.
Conversely an ordinary nondivergent orbit is eventually periodic
and its positive cycle has odd density strictly below $\log_3 2$,
so it cannot satisfy this bound. Relative to another source this
permits level as large as
$q_x(t)-t\log_3 2+O(\log(t+1))$, potentially linear.
It does not require sublinear relative loss, nor exclude a distinct
amplitude-based proof. No stochastic supplier follows.

The [expanding pole grammar](expanding_renewal.md) supplies
nonmerging correlated formal tapes with equal supercritical
input and output odd densities, bounded levels and insertion
bound four. Its finite coefficient bank avoids $000$.
Thus neither biased frequency alone nor the absence of
merger yields the Bernoulli conclusion. Positive ordinary
completion of those tapes remains open.

The stochastic and algebraic observations coexist with the
native $3x-1$ and $5x+1$ cycles. None supplies a
map-uniform descent argument. Positive ternary arithmetic
enters the exact guard residues and the full depth consumer;
ordinary integrality must enter the remaining supplier itself.
