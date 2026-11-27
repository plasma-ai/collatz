---
name: theory/models_computation/moving_scale_hubs/L5435_saturated_escape_equivalence/_proof
title: "Saturated fork mass and complete escape mass \u2014 argument"
desc: "A summable root cap preserves fixed-root pressure without imposing a quantitative record rate, but its decay remains equivalent to boundedness."
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# Saturated fork mass and complete escape mass — argument

[[theory/models_computation/moving_scale_hubs/L5435_saturated_escape_equivalence/_index|Claim and standing]]

Put \(q(v)=1/(v(v+1))\), whose sum over all positive integers is 1.
If all roots are bounded, \(f_{2A}(v)=0\) eventually for each fixed \(v\).
The summable cap permits dominated convergence, giving \(S(A)\to0\).

Conversely, a fixed fertile odd point \(w\) on an unbounded orbit has,
by L5434, a local contribution at least \(c_wA^{21/16}\). Dividing by
\(2^{\lfloor41i/32\rfloor}\) makes that term tend to infinity, since
\(21/16>41/32\). Its capped contribution is therefore eventually
\(q(w)>0\) at every dyadic height. Even zero liminf is impossible.
The same proof makes a zero liminf of Cesaro averages equivalent too.

The dyadic density \(\mu(n)=2^{-2r-1}\) on \([2^r,2^{r+1})\)
has shell mass \(2^{-r-1}\), total mass 1 and tail \(1/H\) at
dyadic \(H\). Extend \(f_H(n)=1\) for \(n\ge H\). The indicators
decrease to the indicator of an unbounded orbit. Dominated convergence
gives the stated limit of \(F\); every \(\mu(n)>0\), so its zero
limit is again equivalent to boundedness.
For \(2^r\le v<2^{r+1}\), \(q(v)\le2\mu(v)\). Termwise capping
therefore gives \(S(A)\le2F(2A)\).

## A failed positive supplier

A pointwise incoming contraction for positive weights
\(c_{n\bmod M}n^{-s}\), \(s>0\), is false even on exiting roots.
For \(M=81,H=4096\),
\(u=2591<v=3887<H\), both are 80 modulo 81, and
\(T(u)=v\), \(T(v)=5831\ge H\).
The one incoming term at \(v\) already has larger weight than \(v\).

For any fixed modulus and block length \(k\), choose an odd \(v\)
with \(v+1\) divisible by \(2\cdot3^kM\), in \([3H/4,H)\) for
a sufficiently large dyadic \(H\). Then
\(u_j=2^j(v+1)/3^j-1\), \(1\le j\le k\), are smaller positive
odd integers of the same residue \(-1\pmod M\), and their inverse-one
chain leads to \(v\) and then exits. A fixed block does not repair this
particular contraction. This says nothing against a global, signed or
nonlinear estimate on actual first-dip weights.

Finite tests resolve all exit/cycle labels at 27 three-map graph instances.
Only separate complete-maximum diagnostics have explicit caps: 400 bits or
20000 steps. A quinary unresolved trace is not a divergent orbit. Persistent
finite root contributions merely record an excursion past several boundaries;
they do not supply decay of \(F\).
