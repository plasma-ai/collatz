---
name: theory/models_computation/pair_trace/L6045_integer_conditioning_bound/_proof
desc: "A cut at the fixed source's conditioned odd-count excess gives Haar tails on disjoint positive-source classes."
tags: []
sources: []
created: 2026-10-27T19:46:00Z
updated: 2026-10-27T19:46:00Z
---

# theory/models_computation/pair_trace/L6045_integer_conditioning_bound/_proof

## Actual source capacity

For either positive shortcut branch with multiplier $c$, the output
plus one is at least $c$ times the input plus one. Equality holds for
an odd input. Along a full incoming head this gives

\[
 \gamma_m(m+1)\leq\frac{x_t+1}{A_t}=J_t\leq R.       \tag{3}
\]

The full ternary guard at an integer endpoint gives every integer
inverse state. A legal odd inverse $(2x-1)/3$ of a positive integer
is a positive odd integer; an inverse even step doubles a positive
integer. Thus (3) applies to every completely guarded head, with no
extra parity assumption and no discarded incoming digits.

If one source meets two original endpoints, the later head is the
earlier head followed by the actual original suffix. The relative
clock and count excess are unchanged. A second path to the same
endpoint would make that endpoint periodic. This proves uniqueness
of the source labels used in the statement.

The original source has relative clock one. Every head with relative
clock at least $1/2$ starts at $m+1\leq2R$, a finite set. Hence
$\Gamma$ is finite and attained. Set $a=R/\Gamma$; (3) at an
attainer gives $a\geq2$. The disjoint source classes therefore satisfy

\[
 \begin{split}
 \sum_{k\geq1} b_k
 &\leq\sum_{m\geq1}\min\{1,a^2/(m+1)^2\}\\
 &\leq\int_1^\infty\min\{1,a^2/u^2\}\,du
 =2a-1.                                             \tag{4}
 \end{split}
\]

Only positive integers are counted here, once each. A family of formal
words, independently chosen ternary residues, or arbitrary rational
sources does not supply (4).

## Conditioning and the complete cut

Fix $k\geq1$ and write $\eta=n+3^k u$, with $u$ Haar on $\mathbb Z_3$.
Suppose an incoming word $v$ at $F_{w_t}(\eta)$ has length $M$,
count $P$, and relative clock greater than $\Gamma$.
If $P\leq O_t+k$, its full guard is constant on this ball: changing
$n$ to $\eta$ changes the guard numerator by
$2^{M-t}3^{O_t+k}u$. It would then be fully guarded at the actual
endpoint $x_t$, contrary to the definition of $\Gamma$.
Therefore $P>O_t+k$.

Read $v$ backwards and cut immediately after its $(O_t+k)$-th odd
inverse step. Denote the exposed suffix by $q$, its length by $s$,
and its count by $O_t+k$. The suffix starts with an odd letter.
Its entire guard is constant on the conditioned ball, so at $n$ its
source is an actual positive odd integer $m$. Its relative clock is

\[
 \gamma_m=3^k2^{t-s}\leq\Gamma,
\]

and its source at the varying coordinate is exactly

\[
 z(\eta)=\frac{2^sF_{w_t}(\eta)-C_q}{3^{O_t+k}}
        =m+2^{s-t}u.                                \tag{5}
\]

Every power of two is a ternary unit, including negative powers.
Thus (5) is Haar on $\mathbb Z_3$. If $v=pq$, the remaining head
still has its full guard

\[
 3^{|p|_1}\mid 2^{|p|}z(\eta)-C_p.
\]

The original larger guard has been factored, not truncated. A gain
through this suffix requires $K(z(\eta))>\Gamma/\gamma_m$.
The threshold is at least one, so
[[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_index|the Haar clock tail]]
bounds this event by $(\gamma_m/\Gamma)^2$.

If two cut suffixes give the same actual source $m$, uniqueness of
its clock makes (5) the same affine function. They contribute one
event, even if they appear at arbitrarily many original horizons.
Every cut belongs to the class $e(m)=k$. The countable union bound
over these sources proves (1); it assumes no independence of their
ternary events. Equation (4) makes $b_k$ summable and hence tending
to zero. For sufficiently large $k$ the complement occupies positive
conditional measure in a ball of positive Haar measure.

## Signed boundaries

For count $O_t$ and length $t+\delta$, the guard gives

\[
 z=2^\delta n+
   \frac{2^\delta C_{w_t}-C_v}{3^{O_t}}=Dn+h.
\]

Here $h$ is an integer. Positivity gives its lower bound, and (3)
with relative clock $1/D$ gives its upper bound in (2).
Appending an actual original suffix changes neither $z$, $h$ nor
$\delta$. At a fixed $D$, there are at most $\lfloor DR\rfloor$
positive possible sources, so the increasing set stabilizes. No
uniform stabilization time, or paid release before that time, follows.

## Controls and verification

The three-minus map has the same ternary Haar tail after reflection,
but (3) uses the positive intercept. Its cycle $5,7,10$ is also
excluded by nonperiodicity and has unbounded incoming clocks.
For the five-plus map the positive-source capacity still holds, but
the squared-clock stopping calculation has weights $1/4$ and $5/4$,
whose sum is $3/2$ instead of one. The invoked Haar tail is not
available. Neither control is claimed convergent.

This is an author proof. The finite evidence checks source labels,
full conductors, suffix invariance and the numerical bound on the
27 prefix. It supplies no hypothetical divergent integer orbit.
