---
name: theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_proof
desc: "Rational enclosure method and exhaustive finite domains for the harmonic counterexamples."
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_proof

***

This is the author-recorded computational proof of the
[[theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_index|finite witness statement]].
The retained
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/main.py|entry point]]
recomputes all inputs. Its checks, including every overflow guard, remain
active with Python optimization enabled.

## Harmonic intervals

For $0<u\le1$ and integer $T\ge1$,

$$
 0\le U(u)-\sum_{j=1}^T\frac{u}{j(j+u)}
 \le u\sum_{j>T}j^{-2}\le u/T.                        \tag{1}
$$

For $x>1$, let $z=(x-1)/(x+1)$. Integrating the geometric series gives

$$
 2\sum_{j=0}^{L-1}\frac{z^{2j+1}}{2j+1}
 \le\log x\le
 2\sum_{j=0}^{L-1}\frac{z^{2j+1}}{2j+1}
   +\frac{2z^{2L+1}}{(2L+1)(1-z^2)}.                 \tag{2}
$$

All terms in (1)--(2) are rational at the arguments used.

The large marking checks take fixed-point scale $S=2^{16}$,
$T=32$ and $L=48$. Each rational summand is rounded down and up separately.
The entire positive tail in (1) is added to the upper endpoint for $U$.
Together with rounded bounds for $q/r$ and $(o+1)\log3$, this gives
integer intervals for $Sf(r,q)$. Coefficients $\binom ok$ are nonnegative,
so integer summation gives outward intervals for every $SA_{n,k}$.

The tree starts at $(2,3)$ and generates both actual canonical children.
At depth $n$ its $2^n$ states are streamed in chunks of $2^{17}$, without
pruning. The exact row count is checked. Within a chunk, NumPy uses signed
64-bit integers. The following checks occur before its arithmetic:

$$
 (S+T(T+1))3^{n+1}<2^{63},\qquad
 2^{17}S(3\cdot2^{n-1}+2(n+1)+2)<2^{63}.              \tag{3}
$$

The first bounds numerators, denominators and their sum in ceiling division.
For the second, the canonical-source identity gives
$q/r=3\cdot2^n/\theta_n\le3\cdot2^{n-1}$ because the root's
ordinary sources satisfy $\theta_n\ge m\ge2$.
Also $\log3<2$, $0\le U\le1$, and the rounding allowance fits (3).
Thus every subset sum in a chunk is safe. All across-chunk totals and
binomial transforms use arbitrary-precision integers.

For $n=27$ the lower endpoint for

$$
 \frac{2(k+1)A_{n,k+1}-(n-k)A_{n,k}}
 {(n-k)\binom nk2^{n-k}}
   =M_{n,k+1}-M_{n,k}
$$

at $k=5$ is exactly the first rational on the card.
For $n=28$, subtracting an upper endpoint for $M_{28,0}$ from a lower
endpoint for $M_{28,8}$ gives the second displayed marked-mean witness.
Every coefficient's upper endpoint is negative at both depths.

Write $m_k^-\le M_{n,k}\le m_k^+$. Then

$$
 \sum_k\tau_{n,k}(m_{k+1}^- -m_k^+)_+
 \le V_n\le
 \sum_k\tau_{n,k}(m_{k+1}^+ -m_k^-)_+.                \tag{4}
$$

The code computes the rational $\tau$ exactly and verifies that both
lower bounds are positive and both upper bounds are less than $1/8$.
For orientation, outward decimal descriptions are
$0.02556<V_{27}<0.04632$ and $0.05544<V_{28}<0.09459$.
Only the exact comparisons in (4) certify the claim.

The positional witness uses all 32 words at depth five, scale $2^{96}$
and 16 harmonic terms. It subtracts the full 16-word even average from
the full 16-word odd average at position three, with outward endpoints.

## Independent loss enclosure

For $y$ as in L7795, set $s_j=y+2qj$. Positivity and $s_j\ge2qj$ give

$$
 \sum_{j\ge T}\frac{2q}{s_j(3s_j+1)}
       \le\frac1{6q}\sum_{j\ge T}j^{-2}
       \le\frac1{6q(T-1)} \quad(T\ge2).              \tag{5}
$$

Under fair branching from $(2,3)$,
$J^n(1/q)=(2/3)^n/3$. Consequently the complete mean tail is at most
$(2/3)^n/[18(T-1)]$.

The checker uses $S=2^{16}$ and $T=16$, and streams every word at depths
24 and 25 in chunks of $2^{16}$. If $s_j\le10^9$, it evaluates the
positive rational term by integer floor and ceiling division. Otherwise
$2Sq<s_j(3s_j+1)$, by an explicitly checked bound, so the interval
$[0,1]$ in fixed-point units is valid without forming that denominator.
The small-denominator products, sums and chunk totals have explicit
64-bit guards. Equation (5) pays the infinite tail after averaging.
Equation (2) bounds $\log(4/3)$.

Subtracting the upper endpoints for $\ell_{24}$ and $\ell_{25}$ from
the lower endpoint for $2\log(4/3)$ gives a rational number greater
than $39/10000$. By L7795 this also gives
$M_{26,0}-M_{24,0}>39/20000$.
The loss check is independent of the large harmonic-coefficient sums.

These are finite, reproducible computations, not independently reviewed
analytic or formal proofs. They refute only the specified reductions.
