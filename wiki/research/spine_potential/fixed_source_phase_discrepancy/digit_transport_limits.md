---
name: research/spine_potential/fixed_source_phase_discrepancy/digit_transport_limits
desc: "Exact scope tests distinguish a fair-walk endpoint tilt, a formal unbounded carry tail, and failures of direct rational-base and separate-invariance transports from the actual fixed-source problem."
tags: []
sources: []
created: 2026-10-27T14:35:00Z
updated: 2026-10-27T14:44:16Z
---

# research/spine_potential/fixed_source_phase_discrepancy/digit_transport_limits

***

These tests remove specific proposed shortcuts. They do not prove a
barrier against every fixed-source aggregate estimate. The actual
[[research/spine_potential/fixed_source_phase_discrepancy/joint_root_corrector|ordered digit-block construction]]
keeps the arithmetic information these shortcuts omit.

## The fixed logarithmic coefficient must be nonnegative

For a specified negative $\theta$, finite coefficient stopping does
not imply $B_m(z)\le\theta\log(1/(1-z))+C$. At $m=2$ one has
$\sigma=1$ and $B_2(z)=0$ identically, so no finite $C$ works.
The existential equivalence in
[[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|the logarithmic escape consumer]]
is unaffected: a stopped source admits coefficient zero, and a
supplier can seek any fixed $0\le\theta<40/39$. A negative local
block coefficient paying for an endpoint loss is a different matter;
the final coefficient must include that loss.

## A fair surviving word retains its endpoint tilt

Let $S_H=o_H\log3-H\log2$. For a positive parameter $t$, set

$$
\rho=\frac{(3/2)^t+(1/2)^t}{2},\qquad
Q_t(1)=\frac{(3/2)^t}{2\rho},\quad
Q_t(0)=\frac{(1/2)^t}{2\rho}.
$$

For each particular word $w$ of length $H$ the exact identity is

$$
P_{\rm fair}(w)=\rho^H e^{-tS_H(w)}Q_t(w).
$$

Choose $t$ so that $Q_t(1)=\log2/\log3$; then the tilted
increments have mean zero. Conditioning on coefficient survival still
retains the terminal factor $e^{-tS_H}$. At length three the surviving
words are $111$ and $110$. They have the same fair mass, different
terminal heights, and unequal tilted masses. Replacing the fair
conditioned law by an unweighted zero-mean meander is therefore already
false on this finite example. No asymptotic law for the area follows
from this identity alone.

## Exponential growth from the origin does not bound future carry tails

Consider the formal word

$$
1^4 0\;1^8 0^2\;1^{12}0^3\;\cdots,
$$

and let its homogeneous coefficient be $\lambda_u$. The $k$th block
$1^{4k}0^k$ has length $5k$ and multiplier $(81/32)^k$. At block
endpoints, $\lambda_u^{10}/2^u$ increases because
$81^{10}>2^{55}$. Within a block it increases on the odd segment and
decreases on the even segment to an endpoint larger than its initial
value. Hence $\lambda_u\ge2^{u/10}$ for every $u$, and
$\sum_{v\text{ even letter}}1/\lambda_v$ converges.

Nevertheless, at the start $u$ of its $k$ consecutive even letters,

$$
\sum_{v\ge u,\ v\text{ even letter}}\frac{\lambda_u}{\lambda_v}
\ge1+2+\cdots+2^{k-1}=2^k-1.
$$

Thus exponential growth from time zero, even with a convergent carry,
does not imply a uniformly bounded future-normalized tail. This is a
formal-word countermodel to that implication. It is **not** an orbit of
a demonstrated positive integer, and is not a counterexample to the
Collatz supplier.

For an actual finite integer orbit, the exact replacement retains its
terminal carry. With $y_u=x_u+1$ and
$\Gamma_H=(x_H+1)/\lambda_H$,

$$
y_u+\sum_{u\le v<H,\ x_v\ {
m even}}\frac{\lambda_u}{\lambda_v}
=\Gamma_H\lambda_u\qquad(0\le u\le H).
$$

This follows by subtracting the two shifted-carry identities. It keeps
one source and both endpoints; dropping the future term or assuming it
uniformly bounded is an additional unproved input. The convergence of
$\Gamma_H$ on an infinite survivor is supplied only by the qualified
[[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|integer-rank consumer]].

## Direct rational-base digits do not encode both branches

Trying to put the actual shifted transition in the fixed-alphabet form
$2y'=3y+a$ requires $a=0$ when $y$ is even and $a=1-2y$ when $y$
is odd. The latter is unbounded below. At source 27, time two has
$y=63\to32$, requiring $a=-125$. Thus this direct transport cannot
use a fixed finite digit alphabet. A new conjugacy or an augmented
state would be needed; this does not exclude all rational-base tools.

Even the blocks $1$ and $110$ have different multiplicative slopes
$3/2$ and $9/8$. They cannot both be positive integer powers of one
rational base: their prime-valuation vectors $(1,-1)$ and $(2,-3)$
are not proportional. A common-base block coding needs more structure.

## Conditional branch balance is not separate invariance

On $\mathbb R/\mathbb Z$ put mass $1/2$ at each of $1/5$ and
$2/5$. Send $1/5$ by multiplication by two and $2/5$ by
multiplication by three. These selected branches exchange the two
points, preserving the measure. Multiplication by two alone sends
the support to $\{2/5,4/5\}$; multiplication by three alone sends
it to $\{3/5,1/5\}$. Neither preserves the measure.

Therefore conditional branch balance, even for commuting ambient
maps, does not imply separate invariance under both maps. An invariant
measure theorem requiring both invariances cannot be applied on that
basis. This relaxed example is not asserted to arise from the
Collatz system. Additional invariance derived from its actual carries
would be a distinct missing input.

## Consequence for the live argument

The exact shifted recurrence with positive integer states already
determines the actual orbit. A model which also imposes that recurrence
does not become vacuous merely because it retains the difficult
arithmetic. Conversely, a relaxed countermodel only refutes an estimate
that used the relaxed premises alone. These tests do not prohibit an
ordered aggregate norm. The joint-root construction specifies one
such norm and leaves its precise uniform arithmetic estimate open.

The deductions on this page are author-recorded. Its formal and
measure countermodels are explicitly distinguished from ordinary
integer orbit witnesses.
