---
name: theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/_proof
desc: "Short unit inverses and full all-odd guards create ternary holes without selecting their center."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:00:00Z
---

# theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/_proof

## Unit cuts at every excess

For each positive integer unit $x$, an inverse odd block
$I_a(x)=(2^a x-1)/3$ is a positive odd unit with $a\leq4$.
The following table verifies all residues modulo nine:

| $x\bmod9$ | 1 | 2 | 4 | 5 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| $a$ | 2 | 1 | 2 | 3 | 4 | 1 |

Its actual forward head is $1\,0^{a-1}$. At a unit endpoint $x_t$,
compose $O+k$ such inverses. This gives a positive odd unit $m$ and
a head $q$ of length $s\leq4(O+k)$ such that

\[
 2^s x_t-C_q=3^{O+k}m,\qquad
 \gamma_m=3^k2^{t-s}\geq c(3/16)^k,
 \quad c=2^{t-4O}.
\]

This source belongs to excess class $k$. Its squared contribution
gives $b_k\geq(c/\Gamma)^2(9/256)^k>0$. Nonperiodicity supplies the
unique source labels used by L6045. This geometric lower bound is
compatible with that theorem's summable upper bound; it forces no gain.

## Complete nearby gains

Choose the least $Q\geq1$ with $\gamma_m(3/2)^Q>\Gamma$. The
all-odd head $1^Q$ into $z$ has full guard and source

\[
 3^Q\mid z+1,\qquad a+1=\frac{2^Q(z+1)}{3^Q}.
\]

On the word-fixed ternary ball $\eta=n+3^k u$, the cut coordinate is
$z=m+2^{s-t}u$. Since powers of two are ternary units, the full guard
selects one residue class of $u$ modulo $3^Q$, of conditional measure
$3^{-Q}$. The complete head is $1^Qq$, with conductor $3^{O+k+Q}$.
Furthermore

\[
 Q\leq1+\log_{3/2}(\Gamma/c)+k\log_{3/2}(16/3).
\]

To keep the finite original binary word as well, take

\[
 \eta=n+2^t3^k v_0,\qquad z=m+2^s v_0,
 \qquad v_0\equiv-2^{-s}(m+1)\pmod{3^Q},
 \quad0\leq v_0<3^Q.
\]

The residue $v_0$ cannot be zero, since otherwise the original
endpoint would admit an incoming clock greater than $\Gamma$.
Thus $\eta>n$, $z>0$, and $a$ is a positive integer. The full identity

\[
 2^{s+Q}F_{w_t}(\eta)-C_{1^Qq}=3^{O+k+Q}a
\]

implies every intermediate integer and parity; equivalently both
literal trajectories can be followed. This constructs gains at changed
starts, without discarding any incoming digits. The decreasing relative
hole sizes do not imply uniform porosity or contradict density one at $n$.

For a fixed word containing an odd letter and any fixed finite clock
threshold, the relaxed gain set is open and dense in $\mathbb Z_3$.
Openness follows from the finite congruence guards. In any ternary ball,
CRT gives a positive integer with the prescribed binary word. Its
endpoint is a ternary unit. Take a sufficiently deep unit cut. If it
already exceeds the threshold its congruence class pays; otherwise
prepend enough odd steps as above. A positive lift in the resulting
class stays in the original ball. For the empty word this proof applies
within the unit residue classes. No claim about the original center
follows from the choice of a new integer in a ball.

## The tight integer seven

At endpoint seven, an incoming clock $\gamma>1$ would have a source
$m$ with $\gamma(m+1)\leq8$, hence $m\leq6$. The complete trajectories
of $1,\ldots,6$ avoid seven. The empty head has clock one, so
$\Gamma=1$. The endpoint itself is nonperiodic and reaches the cycle
$1,2$.

All canonical odd sources with exactly one odd input are

\[
 m_j=\frac{7\cdot4^{j+1}-1}{3},\qquad
 q_j=1\,0^{2j+1},\qquad
 \gamma_j=\frac3{4^{j+1}},\qquad j\geq0.
\]

Indeed integrality requires an even zero-adjusted inverse exponent,
and the source must be odd. Therefore

\[
 b_1=\sum_{j\geq0}\frac9{16^{j+1}}=\frac35.
\]

Every fixed positive excess $k$ has infinitely many odd unit sources:
first take $k-1$ unit inverse blocks, then replace the last chosen
exponent $a$ by $a+6j$. Since $2^6\equiv1\pmod9$, the unit guard
persists, and the resulting sources increase strictly. They all join
seven and hence converge. Fixed excess does not imply a finite pool,
even for convergent donors. A separate positive lower clock bound
would make the pool finite by source capacity.

Let $S$ be the relaxed threshold-one survivor on $7+3\mathbb Z_3$.
L6045 gives $\mu(S\mid7+3\mathbb Z_3)\geq1-b_1=2/5$ and ternary
density one at seven. The preceding density argument makes $S$
closed and nowhere dense relative to that ball. It contains the
actual tight positive integer seven. For example $k=1$, $q=1000$,
$m=37$, $Q=5$ give $v_0=28$, new start $91$ and source $63$:

\[
 T^9(63)=91,\qquad w=111111000,\qquad 3^6/2^9=729/512>1.
\]

The complete conductor of this head fails at seven. Nearby gains and
empty survivor interior therefore do not force a gain at that center.
This is a finite-endpoint counterexample to that inference, not a
counterexample to all-start JOIN or to a statement about infinite
divergent original orbits.

## The unchanged annulus and controls

Two integers with the same length-$t$ binary word and the same $k$
ternary digits differ by a multiple of $2^t3^k$. If this exceeds the
width $N$ of $I_N=(N,2N]$, only the original integer can lie in that
annulus. The gains constructed above then all fall outside it. Already
$t=10$ isolates $27$ in $(16,32]$; at horizons $231$ and $259$,
$2^t$ exceeds the entire annulus $(2^{27},2^{28}]$. A survival ceiling
can exclude a changed start even sooner. The original weight cannot
be assigned to a new CRT lift.

The three-minus cycle $5,7,10$ has incoming period clock $9/8$,
so repetition violates the finite-envelope hypothesis. For five-plus,
the squared inverse flow has weights $1/4$ and $5/4$, so the Haar
estimate invoked through L6045 is unavailable. Neither control is
asserted convergent. The result uses actual positive integer sources
for both capacity and unit inverses; it gives no fixed-source selector.
