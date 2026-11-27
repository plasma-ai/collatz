---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_clock_models
desc: "Exact Haar upper tails, a separate independent branching model, and the loss caused by conditioning on one bounded positive source."
tags: []
sources: []
created: 2026-10-26T14:00:00Z
updated: 2026-10-26T14:00:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_clock_models

The upper-tail theorem
[[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_index|L6010]]
proves \(\mu\{K\geq t\}\leq t^{-2}\) and
\(\mathbb EK^p\leq2/(2-p)\) for \(0<p<2\). It does not
supply the [actual-source arrival](fresh_side_clocks.md) needed for
JOIN. All derivations below are author-recorded. The independent model
is defined here as a separate probability space, not an identification
with the arithmetic inverse tree.

## Shared arithmetic digits

At \(z=2+3a\), the odd inverse child is \(1+2a\); after two
doublings, the odd inverse child is \(5+8a\). Their residues modulo
three range over exactly

\[
 (1,2),\quad(0,1),\quad(2,0).
\]

They do not have nine independent pairs. The Haar theorem survives
this dependence because it only uses each word's complete cylinder.
At inverse depth 12, the union and sum of first-crossing cylinder
measures are different:

| Threshold | Union measure | Sum of measures |
| --- | --- | --- |
| \(3/2\) | \(280/729\) | \(2602/6561\) |
| \(2\) | \(329/2187\) | \(116/729\) |
| \(3\) | \(386/6561\) | \(415/6561\) |
| \(4\) | \(523/19683\) | \(583/19683\) |

These exact finite checks are retained with L6010. Even an unconditional
counting version requires a new argument: among positive endpoints
\(1,2\), half have \(\kappa\geq3/2\), exceeding the Haar upper
bound \(4/9\).

## The independent skeleton

Define an independent branching model with a deterministic child of
clock \(1/4\) and a second child of clock \(R\), where
\(R=0,3/4,3/2\) with probabilities \(1/3\) each; zero means no
second child. Every surviving child starts an independent copy. Let
\(K_*\) be the maximum product of edge clocks, including the root.
Its word-moment function is

\[
 m_*(\theta)=4^{-\theta}
       +\frac{(3/4)^\theta+(3/2)^\theta}{3}.
\]

The critical roots are 1 and 2; strict convexity makes the word sum
integrable at any exponent between them. Thus \(K_*\) is finite
and attained almost surely.

For \(t>1\), let \(N_t\) count first crossings and
\(q(t)=\mathbb EN_t\). At exponent two the tilted offspring
weights are \(1/16,3/16,12/16\), on respective clocks
\(1/4,3/4,3/2\). Their logarithmic drift is positive since
\(3^{15}>2^{20}\). A tilted path crosses every fixed level, and
its overshoot is below \(3t/2\). Hence

\[
 \frac4{9t^2}\leq q(t)\leq t^{-2}.
\]

Write \(g(t)=\mathbb E[N_t(N_t-1)]\), setting \(q(t)=1\),
\(g(t)=0\) when \(t\leq1\). Offspring independence gives

\[
 g(t)=g(4t)+\frac{g(2t/3)+g(4t/3)}3
       +\frac23q(4t)\bigl(q(2t/3)+q(4t/3)\bigr).
\]

The last term is at most \((15/128)t^{-4}\), also when an argument
of \(q\) is below one because \(q(u)\leq u^{-2}\) there.
The function

\[
 h(t)=t^{-2}-\frac5{34}t^{-4}
\]

is nonnegative for \(t\geq2/3\) and is a supersolution. Indeed
\(m_*(2)=1\), \(m_*(4)=115/64\), and
\((5/34)(115/64-1)=15/128\). Finite-depth induction uses the
boundary \(g=0\leq h\) on \([2/3,1]\); monotone convergence
then gives \(g(t)\leq h(t)\leq t^{-2}\). Cauchy--Schwarz yields

\[
 \frac8{81t^2}\leq\Pr(K_*\geq t)\leq t^{-2},\qquad t>1.
\]

This proves order \(t^{-2}\), a finite first moment, and an infinite
second moment for this independent model. It does not prove an
asymptotic constant, nor a lower bound for the correlated arithmetic
Haar tree.

## Multiplier five and the negative-sign control

For \(5x+1\), the Haar word-moment function is
\(m_5(\theta)=(1+5^{\theta-1})/2^\theta\). It is less than
one at \(\theta=2/3\). Exact certificates are

\[
 41^3<5\cdot24^3,\qquad65^3<4\cdot41^3.
\]

The first gives \(5^{1/3}>41/24\), and the second gives
\((1+5^{-1/3})^3<(65/41)^3<4\). The word sum therefore proves
almost-sure finiteness and attainment for the formal \(5x+1\)
maximum too. Its critical exponent one gives a stopping-line upper
bound \(1/t\), which does not prove a finite first moment.
An assertion of almost-sure unboundedness for this formal maximum is
false. No assertion about a particular positive \(5x+1\) orbit
follows from almost-sure finiteness.

For \(3x-1\), L6010's bound still holds, while \(K(5)=\infty\)
on its positive cycle. Both controls rule out using these measure
statements alone as an all-source convergence argument.

## Conditioning on the original source

Let \(x_s=(3^O n+C)/2^s\) be one actual positive integer prefix,
\(A_s=3^O/2^s\), and \(L_s=x_s/A_s\). Its full ternary
cylinder has lifts

\[
 x_s+3^O j,\qquad n+2^s j,\qquad L_s+2^s j.             \tag{1}
\]

The three expressions are endpoint, source, and normalized height.
If \(2^s>n\) and \(L_s\leq B<2^s\), positivity and the height
cap select only \(j=0\). For source 27 with \(B=30\), this
already holds at \((s,x_s,O)=(27,251,19),(40,1822,29),(58,46,37)\).
Resampling high ternary digits replaces the physical integer.

Using the Haar bound conditionally on a cylinder of mass \(3^{-O}\)
gives only

\[
 \Pr(K\geq\epsilon A_s\mid\text{cylinder})
 \leq\min\left(1,\frac{4^s}{\epsilon^2 3^O}\right).    \tag{2}
\]

Before truncation this is at least \((4/3)^s/\epsilon^2\).
At an odd fresh side the forced modulus is \(3^{O+1}\); at an
eligible even side it is \(3^{O-1}\). Those fixed shifts do not
remove the loss. Equation (2) is not a fixed-source improvement
supplier. A stronger conditional theorem remains possible and unproved.

For deterministic clocks with \(\sum A_s^{-p}<\infty\) and fields
having the Haar marginal law, one does have
\(\mathbb E\sum\beta_s^p\leq3^p[2/(2-p)]\sum A_s^{-p}\).
This summability holds without independence across times. It neither
excludes a strict gain in every realization nor makes every realization
obey the particular fresh-side constants of L6009.

A simple model illustrates the scope. Take \(A_s=(3/2)^s\),
\(s\geq0\), and \(\beta_s=K_s/(3A_s)\). The union bound gives
\(\Pr(\exists s:\beta_s>1)\leq1/5\), while
\(\mathbb E\sum\sqrt{\beta_s}\leq4/[3(\sqrt3-\sqrt2)]<5\).
With positive probability, all \(\beta_s\leq1\) and the last
sum is at most 32. These numerical restrictions are compatible with
the fresh-side upper budget, but the example has no actual Collatz
source words. It is not a counterexample to the source-conditioned
supplier.

## Finite matching and the remaining input

A baseline census containing the selected endpoints gives an
observed-to-expected ratio exactly one once residue cells are
singletons, for any selection. For example select four marks among
twelve points: their ratio can go from three to one solely because
the residue partition resolves the marks. Such a trend does not show
that the selection is unstructured. Leaving the sample out eventually
gives sparse or empty cells; a larger census does not by itself
resolve the conditional input.

The remaining step is a construction in the positive zero lift in
(1), keeping the full conductor and physical height. The
[fractional-carry attempt](fractional_carry.md) retains this obligation
and identifies exact branches on which every future continuation loses.
