---
name: theory/models_computation/burst_compression/L4667_balanced_pair_cyclotomic_clearing/_proof
title: "Cyclotomic clearing preserves the specified odd class: proof"
desc: "Integral terminal reconstruction, a removable factor, and the full height charge."
tags: []
sources: []
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:30:00Z
---

# Cyclotomic clearing preserves the specified odd class: proof

***

Use [[theory/models_computation/burst_compression/L4666_balanced_pair_gaussian_residual/_index|the balanced-pair blocks of L4666]] and
[[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|the adjacent terminal graph of L4498]]. Write
$\mathcal P$ for the first $t$ even terminal columns and $\mathcal F$ for
their complement. The old terminal pivot columns are the first $n$
consecutive columns $c,\ldots,c+n-1$; they contain $\mathcal P$.
The old terminal free columns $c+n,\ldots,2n$ are contained in
$\mathcal F$. Coefficient height means the maximum absolute coefficient.

Assume $n≥6$ is divisible by six, as required by the stated terminal
price and the balanced split. For an integral polynomial $g$ with $Sg=0$, set

$$
 R^*=(-UCg/D,g),\qquad D=Y^Kd_t,\qquad
 d_t=\prod_{j=1}^{t-1}(1-Y^{4j}).
$$

Both block rows of $AR^*=0$ vanish. Its old terminal free coordinates
are integral polynomials. Uniqueness over $\mathbb Q((Y))$ for the old
terminal pivot matrix identifies $R^*$ with its integral formal graph.
Consequently $R^*\in\mathbb Z[\![Y]\!]^{2n-c+1}$. Since $d_t(0)=1$,
$UCg/Y^K$ is both an integral power series and a Laurent polynomial.
It is therefore in $\mathbb Z[Y]^t$. This proves the automatic
monomial divisibility without discarding any nonmonomial factor.

Multiply $R^*$ by $d_t$. The result

$$
 R_C=(-UCg/Y^K,d_tg)
$$

is an integral original relation. Its degree is exactly

$$
 L_C=\max\{\deg(UCg)-K,\deg(g)+2t(t-1)\}.
 \tag{1}
$$

The convention $\deg 0=-\infty$ applies to zero blocks.
The coefficient $g_{c+n}(0)$ is unchanged because $d_t(0)=1$.
The terminal free height is at most $2^{t-1}H(g)$, since
$\|d_t\|_1\le2^{t-1}$. All pivot-coordinate costs enter (1).

One factor is universally removable. The identity $UB=DI$, evaluated
at one, gives $U(1)B(1)=0$ because $t\ge2$. Both $B(1)$ and $C(1)$
are all-ones matrices. Each row sum of $U(1)$ vanishes, hence
$U(1)C(1)=0$. Every entry of $UC$ is divisible by $1-Y$.
Coprimality with $Y$ now gives

$$
 \overline R=\left(-\frac{UCg}{Y^K(1-Y)},
                   \frac{d_t}{1-Y}g\right)\in\ker_{\mathbb Z[Y]} A.
 \tag{2}
$$

Its degree is $L_C-1$. The multiplier has constant one, degree
$2t(t-1)-1$, and coefficient norm bounded by

$$
 \left\|\frac{d_t}{1-Y}\right\|_1
 \le \|1+Y+Y^2+Y^3\|_1\prod_{j=2}^{t-1}\|1-Y^{4j}\|_1
 \le 2^t.
$$

Apply the complete terminal-graph estimate to (2):

$$
 \|9^{L_C-1}\overline R(8/9)\|_\infty
 \le576\,72^{L_C-1}\,2^tH(g).
$$

This retains the full denominator. There is no primitive normalization
in this bound, and it still has to be compared with
$R_n=9^{n^2+1}2^{16n^2}$.

## Why the reconstructed maximum is needed

For the fixed word $(1010010101)^\infty$ at $n=6$, the exact input
in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence/_index|the retained evidence]] satisfies

$$
 \deg g=35,\quad K=6,\quad \deg d_t=12,\quad \deg(UCg)=61.
$$

It has the specified odd constant, but $\deg R_C=55>35+12$.
The single-factor reduction has degree $54$. In this particular input
full divisibility also holds and another polynomial reduction yields an
original relation of degree $43$; that does not justify the false bound
$\deg R_C\le\deg g+\deg d_t$.

## Additional cancellation and valuation limits

At a nonzero root $\zeta$ of $d_t$, a pole of order $e$ in $R^*$
would give a nonzero leading residue supported on $\mathcal P$ and
annihilated by the tall block $A_{\mathcal P}(\zeta)$. Full column
rank of that block rules out the pole. Rank deficiency alone neither
forces a pole nor bounds its order. [[theory/models_computation/burst_compression/L4668_automatic_balanced_pair_divisibility/_index|The exact counterexample]]
shows that a pole at one can occur.

For a specialized vector $r$ let
$\alpha=v_2(m_{n+1}(r))$ and
$\beta=\min_k(v_2(r_k)+3u_{n+1-k})$. Multiplication by a common
nonzero scalar shifts both valuations equally; $\alpha-\beta$ is
unchanged. In particular, replacing a degree-$L$ relation by $Y^aR$
and paying its entire new denominator multiplies $r$ by $8^a$.
It destroys oddness when $a>0$ but leaves first-tail excess unchanged.
The finite Thue--Morse $n=6$ input checks this with $a=20$.
Quadratic absolute valuations alone do not disprove a weighted-tail
repair; the full height and the required character remain separate costs.

These polynomial arguments are sign-independent. They do not exclude a
native $3x-1$ or $5x+1$ cycle. The multiplier-five graph specializes at
$8/25$, changes $72^L$ to $200^L$, and its full source-consumer margin
$524-330\log_2 5$ is negative. The ordinary positive integer is used
only by the subsequent source-pair consumer, not by formal reconstruction.
