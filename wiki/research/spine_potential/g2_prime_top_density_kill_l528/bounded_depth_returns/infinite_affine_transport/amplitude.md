---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/amplitude
title: "Amplitude control and its exact scope"
desc: "The ordinary amplitude dichotomy, finite compensated level growth and selector counterexamples distinguish the paid divergence gap from the separate H2 gap."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T19:08:25Z
---

# Amplitude control and its exact scope

***

The shifted amplitude of an ordinary positive orbit is
$F_x(t)=(x_t+1)2^t/3^{q_x(t)}$.
[[theory/g2_divergence/L9404_subexponential_amplitude_criterion/_index|Its monotonicity and polynomial-versus-exponential dichotomy]]
give the exact divergence condition

$$
\liminf_{t\to\infty}\frac{\log(F_y(t)/F_x(t))}{t}\le0
$$

when the source diverges. The stronger cofinal bound $F_y\le C F_x$
is sufficient, but no equivalence with that stronger condition is proved.
Neither condition supplies H2.

Minimality among divergent H2 originals excludes smaller divergent H2
outputs. It does not, without an additional theorem, say that every
smaller output converges: a smaller divergent H1 output is not excluded.
Thus the joint supplier, rather than amplitude alone, gives the
contradiction in [the paid sketch](paid_carry.md).

## Cofinal control is not automatically eventual relative control

Monotonicity and a polynomial upper bound alone do not upgrade cofinal
$g\le Cf$ to eventual $g=O(f)$. Put $a_j=2^{j^2}$,
$t_j=a_j^3$ for $j\ge1$. On $[t_j,t_{j+1})$ let $g=a_j$,
and let $f=a_{j-1}$ until $2t_j$, then $f=a_j$.
Both are positive, nondecreasing and at most $t^{1/3}$.
At $2t_j$ the ratio is one, whereas at $t_j$ it is $2^{2j-1}$.
This refutes the analytic inference, not a conjecture about an
actual Collatz pair.

If $F_x$ is bounded, cofinal $F_y\le C F_x$ does imply bounded $F_y$
by monotonicity. For GE_bin the geometric source multiplier makes
$F_x$ bounded. It is not known here to be bounded on every divergent
H2 source.

The exact relative even-deposit identity remains

$$
\log\frac{F_y(t)}{F_x(t)}
=\log\frac{m+1}{n+1}
+\sum_{\substack{s<t\\y_s\ {\rm even}}}\log\left(1+\frac1{y_s+1}\right)
-\sum_{\substack{s<t\\x_s\ {\rm even}}}\log\left(1+\frac1{x_s+1}\right).
$$

A uniform construction controlling this expression is still missing.

## Positive level drift can be compensated

For $k=q_x-q_y$,
$\log(F_y/F_x)=k\log3+\log(y+1)-\log(x+1)$.
Bounding $k$ separately would strengthen the required amplitude condition.

An exact finite control uses the GE_bin digit word

~~~text
000000100001100010100011100100101100110100111101010111011011111100000
~~~

Its least positive CRT lift in the normalized coset gives a 488-bit
ordinary source; pay $m=n-1$ once. All amplitude ratios through its
first descent at clock 783 are at most two, while the level reaches
108. At clock 483 the source has 552 bits, the output 398 bits, and
$k=97$. At clock 488 those same bit lengths and level persist, beyond
the original bit length. The retained generator and complete replay
are in [the exact evidence](evidence/_index.md). This is a finite
ordinary control, not a divergent path or a cofinal theorem.

## Predictable selections need a source law

With $R=3^k(y+1)-x$, the current coefficient state is determined
before the next source bit, and

$$
\delta=e\iff R\text{ is odd in }\mathbb Z[1/3],\qquad
k_t-k_0=\sum_{\substack{s<t\\R_s\ {\rm even}}}(2e_s-1).
$$

This is a predictable-selection identity. It supplies no independent-bit
law on one ordinary tape.
[[theory/g2_divergence/L9394_bernoulli_gauge_seven_drift/_index|The iid drift theorem fixes gauge seven]].
Extending it to every adjacent gauge-one payment is false:
$n=16a+3,m=n-1$ reads $1100/0101$ and merges at clock four,
a positive-probability cylinder under a nondegenerate iid law.

Every fixed ordinary tape is computable; a computable predictable
selector can simulate it and select exactly its odd clocks, with
selected frequency one. This refutes blanket Church-randomness,
without refuting a special arithmetic theorem for the carry selector.
Even a correct positive level drift would not by itself defeat
compensated amplitude control. An inverse-tree first-moment heuristic
likewise does not prove that a least-original hypothesis has only
finite consequences for its deterministic future.

## Periodic-output approximation does not trigger finite-cover rigidity

Suppose the source diverges but the paid output is eventually periodic,
with period length $h$ and $b$ odd clocks. Positive-cycle arithmetic gives
$3^b<2^h$. Set $\lambda=\log2-(b/h)\log3>0$. Then
$P_y(t)=\exp(-\lambda t+O(1))$. By
[[theory/g2_divergence/L9404_subexponential_amplitude_criterion/_index|the ordinary divergent amplitude bound]],
$F_x(t)=O_n(t^{1/3})$, whereas $F_y$ has exponential rate $\lambda$.
Thus $Q\ge\exp(\lambda t-O(\log t))$.

In the normalized coefficient $A=3^{-k}=P_y/P_x$,
$Ax=P_y x/P_x=O_n(t^{1/3}e^{-\lambda t})$. Therefore
$B=y-Ax$ approaches the periodic integer output exponentially. This
does not place $B$ in a fixed finite algebraic cover as required by
[[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|the exact finite-cover rigidity theorem]].
Eventually $k>0$, and the coefficient lattice has spacing $3^{-k}$.
Its normalized separation from the periodic integer is
$|B-y|3^k=x\to\infty$, fully compatible with the approximation.
The missing input is a stronger arithmetic separation estimate that
uses the original paid history; exponential closeness by itself is
not a contradiction. For the finite pair $(27,26)$, the output is
already in its native cycle at clock seven while the source remains
above its original through clock 58, so early periodicity alone
also supplies no original descent.
