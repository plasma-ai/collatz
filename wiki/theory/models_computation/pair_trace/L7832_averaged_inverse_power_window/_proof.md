---
name: theory/models_computation/pair_trace/L7832_averaged_inverse_power_window/_proof
desc: "Complete argument and precise limits for L7832."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7832_averaged_inverse_power_window/_proof

***

## Exact inverse sum

The even predecessor of \(m\) is \(2m\). An odd predecessor
exists exactly when \(m\equiv2\pmod3\), and is \((2m-1)/3\).
Substitution into \(y^{-\alpha}\) gives the asserted exact formula.
For fixed real \(\alpha\), the relative coefficient differs by
\(O_\alpha(1/m)\) from
\(2^{-\alpha}+\mathbf1_{m\equiv2\ (3)}(3/2)^\alpha\).
Averaging these relative coefficients over three consecutive large
endpoints therefore gives \(f(\alpha)+O_\alpha(1/m)\).
This is an asymptotic residue average, not the coefficient at each
endpoint or a statement about a returning excursion.

The function \(f\) is strictly convex, tends to infinity at both
ends of the real line, and satisfies \(f(1)=f(2)=1\).
Strict convexity gives \(f<1\) between them; the strictly increasing
secant slopes give \(f>1\) outside. These are its only two roots
of \(f-1\).

## Counting weights and exact scope

For \(s\ge0\) and \(y\le N\), \(y^{-s}\ge N^{-s}\).
Multiplying the given counting lower bound proves the weighted lower
bound. For \(0\le s<1\), comparison with
\(\sum_{y\le N}y^{-s}\sim N^{1-s}/(1-s)\) gives a relative
lower bound asymptotic to \((1-s)N^{\gamma-1}/K\).
It does not yield an annular lower bound from a cumulative count.
For \(s>1\) the total reference sum is bounded, and the displayed
lower bound may be very weak; this says nothing against every possible
nonlocal construction with the inverse-square measure.

The restriction \(s\ge0\) is necessary. Let
\(\Gamma=\mathbb N\setminus\{3,4\}\), \(\gamma=1/2\),
\(K=2\). Its cumulative count is at least \(\sqrt{x}/2\)
for every real \(x\ge1\), but at \(s=-1,N=4\) the proposed
unrestricted inequality would say \(1+2\ge4\).

For 3x-1, the odd predecessor is \((2m+1)/3\), supported on
\(m\equiv1\pmod3\); the same averaged function results and
its cycles survive. For 5x+1 the function is
\(2^{-\alpha}+(1/5)(5/2)^\alpha\), with value \(3/2\) at
\(\alpha=2\). No five-map divergence assertion follows.

## Verification

Author-recorded algebraic proof. No numerical optimization or external
thickness theorem is needed. L7840 supplies actual positive-integer
counterexamples to using this exponent window as a uniform return-column
contraction; its role is comparison, not a dependency of the identity.
