---
name: theory/g0_cycles/L2624_fixed_depth_ordered_shadows/_proof
desc: Every fixed pair of cylinder depths admits arbitrarily long nonintegral simple unit cycles with feasible ordered transported assignments.
tags: []
sources: []
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T04:46:39Z
---

# theory/g0_cycles/L2624_fixed_depth_ordered_shadows/_proof

***

Use the ordered construction of
[[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623]].
Fix positive integers $f,h$. For binary exponent words every cylinder
modulus is at most $Q=2^{2f+1}3^h$. Choose

$$
0<\varepsilon<\min(1/4,1/[6(Q+2)]).
$$

There are arbitrarily large integers $K$ such that, with
$E=\lceil K\log_2 3\rceil$,

$$
\delta=1-3^K/2^E\in(\varepsilon/2,\varepsilon).
$$

To justify the selection, $\log_2 3$ is irrational by unique prime
factorization. The fractional parts of its integer multiples are
dense: pigeonhole gives nonzero circle increments arbitrarily close
to zero, whose successive multiples approximate any circle point;
negative indices lie in the closure of positive ones by the same
recurrence. The closure of the positive multiples is therefore the
whole circle. Every tail has the same closure, so each open interval
is visited at arbitrarily large positive indices. Apply this to the
open interval corresponding to the displayed range of $\delta$.

Put $a=2K-E$, $b=E-K$ and take the two-run word $1^a2^b$. Both runs
are nonempty for large $K$. Write $c=(3/4)^b$ and $\rho=1-\delta$.
Composing the two affine runs gives exactly

$$
y_0=\frac{1+\rho-2c}{\delta},\qquad H=\frac{K}{3\delta}.
$$

The first run rises. Since $y_0>7$ for large $K$, the second falls
back to $y_0$, which is the minimum. Also $y_0<4/\varepsilon$,
uniformly in the chosen $K$. Every proper homogeneous prefix gain
$u_i$ is at least one: it rises along the first run, then decreases
to $4\rho/3>1$ immediately before the closing edge. Hence phase
zero is a homogeneous record and all $u_i\ge1$.

Let $\sigma$ be the rational rank order. The greedy assignment obeys

$$
p_{\sigma(j)}<y_{\sigma(j)}+(j+1)(Q+2).
$$

For $j=0$, its lower endpoint is at most $y_{\sigma(0)}$ and rounding
adds strictly less than its modulus, which is at most $Q$. For the
induction step use $y_{\sigma(j-1)}<y_{\sigma(j)}$: the preceding
bound, the required increase of two, and a rounding error less than
$Q$ imply the displayed inequality. All these are upper bounds for
the actual greedy integers, regardless of how the residue classes
vary along the rank order.

For $K\ge12$,

$$
H-y_0=\frac{K/3-1-\rho+2c}{\delta}
 >\frac{K/3-2}{\delta}
 \ge\frac{K}{6\delta}>K(Q+2).
$$

Since $U_i=y_i+u_i(H-y_0)$ and $u_i\ge1$, every greedy value is
strictly below its upper endpoint. Thus the full ordered assignment
exists at the fixed depths $f,h$.

These rational cycles are not integral for all sufficiently large
chosen $K$. An odd integer realizing the initial $a$ exponent-one
steps must be $-1$ modulo $2^{a+1}$, and hence at least $2^{a+1}-1$.
This contradicts the constant bound $y_0<4/\varepsilon$ as $a$ grows.
The two-run word is primitive. At a rational value of odd numerator
and odd denominator the next exponent is uniquely determined by
its dyadic valuation; a repeated value would force a proper period
of the word. Its cycle is therefore simple.

For any fixed total window budget $B_0\ge2$, apply the theorem with
$f=h=B_0-1$. L2623's nested-cylinder identity then supplies one
ordered assignment satisfying every allowed window at every phase.
The theorem obstructs a depth bounded independently of the source.
It says nothing against depth growing with $H$ and makes no claim
that the whole infinite family satisfies the original rank floors.

## Finite witness with additional rank-floor tests

The exact word $1^{6475}2^{9126}$ has $K=15601$, $E=24727$ and
$285820186<H<285820187$. At $f=h=5$ its full ordered assignment
exists, so the same selected integers satisfy all windows of total
depth at most six. Nevertheless exactly $11121$ of its $15601$
literal rows have nonzero defect. The driver reconstructs every
selected integer and checks these facts, without retaining the
large list as cached output.

The rational source's minimum rank excess has integer part $5623$.
For its sorted values $x_j$, write
$a_0=(x_0-3)/2$ and $a_j=(x_j-x_{j-1})/2-1$ for $j>0$.
For each dyadic $d\le256$, it obeys
$a_j\ge\rho_{12d}(a_j)$, with residues interpreted in the rationals
whose denominators are prime to six. This is the original
modulus-$24d$ rank-floor premise stated in
[[theory/g0_cycles/L2610_cyclic_interval_propagation/_index|L2610's propagation domain]].
Two prefix
coordinates already give a nonzero minor for the quotient vectors
at moduli $2d,3d$, for every dyadic $d\le512$. Their images under
the full literal-row operator remain independent because that
operator and rank cumulation are invertible. Thus these tested
interval areas are strict; this is not a first-loss counterexample.

At $f=h=10$ the first ordered failure is rank $5$, phase $15598$.
The preceding choice is $526215167$. The current cylinder is
individually inhabited, with least choice $279656065$, but its next
representative $1247114881$ exceeds its upper integer endpoint
$677487378$. With $B=\lceil\log_2 H\rceil+2=31$, even the balanced
depths $(15,16)$ reject phase zero. Thus the finite witness does not
refute the growing-depth supplier L2625.

Finally this family has $H$ linear in $K$ on its fixed $\delta$ band
while $\max u_i=(3/2)^a$ grows exponentially. No uniform polynomial
bound on all prefix gains in terms of $H$ holds on this rational
domain. The size criterion in L2623 cannot force every row at
logarithmic depth using such a bound. Additional integer-source
hypotheses are not refuted by this observation.
