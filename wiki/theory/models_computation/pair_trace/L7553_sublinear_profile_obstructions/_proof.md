---
name: theory/models_computation/pair_trace/L7553_sublinear_profile_obstructions/_proof
desc: "Proof of L7553: Positive finite ternary profiles and one valuation-corrected sublinear profile fail inverse edge domination on explicit noncyclic integer families."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7553_sublinear_profile_obstructions/_proof

***

Let \(T\) and \(c\) be the positive shortcut map and its homogeneous
edge coefficient. A nonnegative supersolution \(\Phi\geq a+P\Phi\)
for

\[
(Pf)(x)=\tfrac12 f(2x)+\tfrac32\mathbf1_{x=2\ (3)}f((2x-1)/3)
\]

necessarily satisfies \(\Phi(T(y))\geq c(y)\Phi(y)\) on every
retained edge. It suffices to refute this necessary condition.

## Any fixed ternary profile

For \(h=3^k(2r+1)\), put
\(x=2^h\), \(y=(2^{h+1}-1)/3\). Both are positive integers, \(y\)
is odd, and \(T(y)=x\). The elementary congruence

\[
2^{3^k}\equiv-1\pmod{3^{k+1}}
\]

follows by induction: if \(a=-1+3^{k+1}b\), then
\(a^3=-1\pmod{3^{k+2}}\). Odd powers preserve the congruence.
It follows that both \(x\) and \(y\) are \(-1\pmod{3^k}\).
For large \(h\), \(x>2\) descends through powers of two into the
cycle \(1,2\) without returning to \(x\); \(y\) is likewise
noncyclic. Thus both lie in the domain required in the statement.

For the proposed asymptotic profile, the common positive residue factor
cancels, giving

\[
\frac{\Phi(x)}{(3/2)\Phi(y)}
 \longrightarrow (3/2)^{\theta-1}<1.
\]

Eventually the necessary odd-edge inequality fails. The entire edge can
be placed above any fixed finite absorbing set.

## The valuation correction

The proposed correction is
\(\Phi(x)=(x+1)^\theta(3/2)^{(1-\theta)v_3(x+1)}\).
For every positive integer \(r\), the actual path is

\[
24r-5\ \longmapsto\ 36r-7\ \longmapsto\ 54r-10
 \ \longmapsto\ 27r-5.
\]

Its chronological parity word is 110 and its coefficient is \(9/8\).
Both endpoint valuations \(v_3(x+1)\) are zero. Therefore

\[
\frac{\Phi(27r-5)}{(9/8)\Phi(24r-5)}
 \longrightarrow (9/8)^{\theta-1}<1.
\]

All three edge inequalities would imply the opposite inequality for
this product path. At least one must fail. To ensure noncyclicity without
assuming anything about unknown cycles, take \(h=14+18j\) and
\(r=(2^h+5)/27\). Indeed \(2^{14}=22\pmod{27}\) and
\(2^{18}=1\pmod{27}\), so \(r\) is an integer and the endpoint is
the power of two \(2^h\). Every point on the path is noncyclic and all
of them tend to infinity with \(j\).

This is a reset obstruction to this particular valuation correction.
It proves neither the absence of a nonlocal sublinear potential nor a
lower bound on fresh arrivals. The proof is author-recorded; the shared
evidence checks representative full positive paths and their exact
inequalities at \(\theta=1/2\). The limiting argument above covers
every fixed \(\theta<1\).
