---
name: theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_proof
title: "Boxed predecessors in disjoint first-entry fibres"
desc: "A fixed ordinary root supplies the lower count, while rate and scale quantifiers remain explicit."
created: 2026-10-27T14:00:00Z
updated: 2026-10-27T14:00:00Z
---

# Boxed predecessors in disjoint first-entry fibres

***

For \(n<A\), follow the ordinary plus orbit to its first value
\(e_A(n)\ge A\), or to a repeat below \(A\). This always terminates
inside a finite graph. The nonempty fibres
\(\mathcal F_A(z)=\{1\le n<A:e_A(n)=z\}\) are disjoint; internal
cycles account for every other source. Write
\(\Phi(A)=\max_z|\mathcal F_A(z)|\), with zero if there are no exits.

If a fertile odd \(w\) reaches \(A\ge128w\), apply L5432 at
\(X=A/2\). It supplies at least
\(2^{-46}(A/(2w))^{21/32}\) distinct fertile odd predecessors whose
paths to \(w\) stay at most \(A/2\). All of them then have the same
first exit \(e_A(w)\). With \(\theta=21/32\) and
\(c_0=2^{-46-\theta}\), this proves

\[
\Phi(A)\ge c_0(A/w)^\theta.                                \tag{1}
\]

An unbounded deterministic positive-integer orbit has no repeated value and
eventually leaves every finite set. It contains a fixed fertile odd point:
halve to an odd point; if this is divisible by 3, one odd step followed by
halvings reaches an odd point coprime to 3. This fixed point reaches every
sufficiently large \(A\), so (1) contradicts cofinal
\(\Phi(A)=o(A^\theta)\).

For a moving source \(n\le A/256\) that reaches \(A\), the same
initial normalization reaches a fertile odd \(w\le2n\), through values
at most \(2n<A\). Thus the normalized point also reaches \(A\),
\(A\ge128w\), and

\[
\Phi(A)\ge c_0(A/(2n))^\theta.                             \tag{2}
\]

If \(\Phi(A)\le CA^\rho\), (2) gives
\(n\ge (c_0/C)^{1/\theta}A^{1-\rho/\theta}/2\) for climbers
in this prefix. This conclusion holds at each supplied height. If the
estimate holds at every sufficiently large dyadic height, choose the next
dyadic height above a sufficiently large constant times
\(n^{\theta/(\theta-\rho)}\). Both prefix restrictions are then met,
and \(M(n)<A\). Finite exceptional sources have finite maxima by (1),
so a single constant gives the claimed global polynomial bound. An
arbitrarily sparse cofinal set of heights does not support that next-dyadic
argument; it gives only the stated prefix bounds on its own heights.

## A rate-free hypothesis stays rate-free

Writing \(\Phi(A)=q(A)A^\theta\), the numerical comparison (2)
only gives \(n\ge(c_0/q(A))^{1/\theta}/2\). The condition
\(q(A)\to0\) supplies no power of \(A\). Abstract numerical data
\(M(n)=\lceil e^n\rceil\) with an envelope of order
\((A/\log A)^\theta\) satisfy the form of this lower comparison
for their smallest climber and violate every polynomial maximum bound.
This diagnoses the rate substitution, not the literal Collatz implication:
these numerical data are not asserted to arise from Collatz fibres.

Likewise, the proposed upper law
\(\Phi(A)\le C\log(A)A/m(A)\), where \(m(A)\) is the least
climber, is not proved. Even if supplied, a generic maximum exponent \(B\)
would give only \(O(\log(A)A^{1-1/B})\); this beats (1) by a power
only when \(B<32/11\). Neither a matching exponent-one predecessor
floor nor an arbitrary-rate equivalence is available here.

## The unboxed first dip remains separate

For a target \(a\) and \(Y<a\), let \(h_a(n)\) be the first hit
of \(a\), and \(\sigma_Y(n)\) the first value below \(Y\), with
infinity if absent. The actual hitters \(n\le a\) partition into

\[
\{h_a<\sigma_Y<\infty\},\quad
\{h_a<\infty,\ \sigma_Y=\infty\},\quad
\{\sigma_Y<h_a<\infty\}.                                  \tag{3}
\]

For the third class one may sum first-entry source weights at \(v<Y\)
times the complete later hitting flag at \(v\). The first two classes
are still present, and no finite-horizon estimate pays the later flag.
The finite-box partition used in (1) does not solve this unboxed remainder.
Both partition identities hold for the control maps as well. The plus-map
boxed predecessor theorem is the specific arithmetic input to (1).
