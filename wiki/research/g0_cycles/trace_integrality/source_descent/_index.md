---
name: research/g0_cycles/trace_integrality/source_descent
desc: "Source-derived rotation integrality, bounded height descent and coupled closing windows; the ordinary existence implication remains open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/trace_integrality/source_descent

[[research/g0_cycles/trace_integrality/_index|..]]

[[research/g0_cycles/trace_integrality/source_descent/evidence/_index|evidence/]]: Exact integer and rational evidence for L2636-L2639, the named controls and corrected finite comparison populations.

[[research/g0_cycles/trace_integrality/source_descent/finite_tests|finite_tests]]: Complete finite source-height, rotation, smoothing and window tests, with exact domains and control qualifications.

[[research/g0_cycles/trace_integrality/source_descent/limits|limits]]: Exact failures of monotone completion, denominator monotonicity, ambient independence and unrestricted rotation interpolation, with the missing inputs preserved.

***

The target remains L526 with the original rank (primitive odd period,
maximum). An ordinary source is one positive integer 3x+1 orbit. A
rational cycle scaled by its denominator is a changed-forcing control,
not an ordinary source. All four results below are author-recorded,
tier 0. They supply conditional constructions, not a solution of L526.

The [[research/g0_cycles/trace_integrality/source_arithmetic/_index|source-arithmetic
extension]] adds a partial integer-gap graph without a coprimality
restriction, excludes ordinary sources with at most four states below
half the maximum, determines the two-letter residual from actual states,
and propagates complete proper-window intervals under a cap covering
larger-maximum period descents. The general source-conditioned target
existence gap below remains open.

## The complete argument and its gaps

Assume a nontrivial ordinary cycle, and choose one of least original
rank. Its primitive word e has length K, sum A, D=2^A-3^K>0, A<2K,
states x_i>=3, and D divides its carry at every prime power. Every
literal row 3x_i+1=2^e_i*x_(i+1) is available, with its order retained.

1. [[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|The narrow-cycle
   exclusion]] gives max(x)>2 min(x). This closes the real-size boundary
   case for the height construction, without restricting gcd(K,A).
2. [[theory/g0_cycles/L2637_bounded_height_descent/_index|Bounded heights]]
   give positive same-cell rational targets with strictly smaller maximum.
   Their complete integer condition is F(r)=0 modulo D, where
   F(r)=sum_i w_i*2^(-r_i), w_i=2^(sum_(j<i)e_j)*3^(K-1-i), and
   0<=r_i<=floor(log_2(M/x_i)), r_(i+1)<=r_i+e_i-1.
   **Gap H:** force a nonzero feasible r with F(r)=0. The source supplies
   F(0)=0; a second zero has not been proved. Canonical rational smoothing
   does not preserve this congruence.
3. [[theory/g0_cycles/L2638_source_rotation_supplier/_index|The source-rotation
   law]] supplies an actual full-prime-power implication from two known
   phases of the same integer source. For a two-level profile {0,H},
   the source forces Q|2^H-1, and a proper order ord_Q(2)<H supplies
   an integral smaller-maximum target. This is a proved partial supplier,
   not an assumption that the middle target is integral. **Gap R:**
   force such a useful profile or another source-derived relation.
   Primitive residual orders and adjacent-letter convex-hull rigidity
   are exact tested obstructions to broader formulations.
4. A proper source prefix with free final exponent can change density.
   [[theory/g0_cycles/L2634_free_closing_window/_index|Its finite closing
   bound]] and [[theory/g0_cycles/L2639_coupled_window_interval/_index|the
   coupled integer parameter and all-phase interval]] keep actual source
   integrality and size together. **Gap W:** force a proper window and a
   nonzero integer q giving positive states, an exact dyadic endpoint
   ratio, and a nonfixed target. The interval and closing criterion do
   not force one another. Smaller period permits larger maximum.
5. Any admitted nontrivial target from these constructions contradicts
   leastness. These consumers are complete; no universal supplier is
   established. The proportional trace route also remains available via
   [[theory/g0_cycles/L2630_periodic_trace_integrality/_index|the full signed
   Smith criterion]], with its separate selection gap and coprime limit.

The all-source assertion that every least ordinary countercycle admits
a lower-rank nontrivial ordinary target is equivalent to L526: L526
makes it vacuous, and a supplied target contradicts leastness. The
relative hardness of each restricted construction is not classified as
strictly weaker. No independently confirmed keystone claim is made.

## What the new implication supplies

The rotation law consumes integrality of the source and its own rotated
word. For E=abs(D)/gcd(abs(D),abs(b)), a two-level profile and its carry
sum W obey E|(2^H-1)W. Consequently

```text
gcd(E,2^H-1) | 2^h-1,  0<h<H
    implies E | (2^h-1)W
    implies a positive literal target of smaller original rank.
```

All prime powers are present. The target is not assumed integral, and
the law uses a whole scalar cycle rather than a claim that every signed
trace coefficient is locally integral. This replacement therefore does
not retroactively admit a target to the stronger full Smith image.

For ordinary 3x+1, every H=2 two-level profile succeeds. A least source
with exponent alphabet {1,3} is excluded on this basis. General convex
interpolation cannot extend this to alphabet {1,2}: the convex hull of
rotations of a binary vector has no other integer points. A nonbalanced
adjacent-letter source remains a concrete hard class, although height
moves can leave that convex hull.

## The next construction problem

For a proper window of t<K steps, let P be its first t-1 exponents,
S=sum(P), X_i the actual source states, C=3X_(t-1)+1, and
c_i=2^(S+1-S_i)*3^i. Every literal target with this prefix has

```text
Y_i = X_i-c_i*q,  q integer,
2^k = (C-2*3^t*q)/(X_0-2^(S+1)*q),
3^t < 2^(S+k) <= 3^t+rho_(P,k)(3).
```

Positivity at every phase gives an upper bound on q, with no lower
bound. Requiring maximum at most M also gives the lower bound of L2639,
but must remain an optional restriction. The first tests retain a
proper-period return with maximum greater than M; deleting it would
change the original rank problem.

A useful next law would relate these common integer parameters for
overlapping windows using the complete ordinary source closure, then
force one bounded k with an integral positive nonfixed return. The
derivative of the endpoint ratio is positive, but monotonicity alone
does not force a dyadic value at an integer q. This is a precise
extension problem; neither enumeration nor a new divisor notation
settles it. The tested height and rotation constructions provide
alternative source relations, with their failures stated in
[[research/g0_cycles/trace_integrality/source_descent/limits|the limitations
account]]. The [[research/g0_cycles/trace_integrality/source_descent/finite_tests|exact
finite tests]] preserve the controls and do not supply an ordinary example.
