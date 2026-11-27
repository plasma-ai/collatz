---
name: theory/models_computation/recursive_capture/L5851_relative_guard_mass/_proof
desc: "Exact argument and scope for L5851."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5851_relative_guard_mass/_proof

***

Write f(zeta)=(3^a_f*zeta+C)/2^b_f. Multiplication by the dyadic
unit2^b_f turns its guard into a linear congruence with coefficient
3^a_f. When a_W>a_f the fixed offset must vanish modulo3^a_f;
if it does, division gives exactly one class modulo3^(a_W-a_f).
When a_W<=a_f the variable term vanishes, leaving a condition either
always true or impossible. These give the stated measures.

For f=o^t, the inverse V^t retraces f on every ternary input: its
guards are automatic. The remaining U,V have combined endpoint
(8n-3)/9 and exactly the guard n=6 mod 9. The corresponding forward
word is W=ouo^t, so a_W=t+2. The strictly paying guard has measure
1/9 independently of t, whereas sigma_f=(3/2)^t tends to infinity.
The proposed decay at every prefix is therefore false for the
unreduced language.

Removing the common suffix of f and W removes this duplicate, but
does not prove any reduced-language probability bound. For theta>0
such that

    g(theta)=(1/3)*(3/2)^theta+(1/3)*(3/4)^theta+(1/4)^theta <1,

the naive sum over all words gives only
3^a_f*sigma_f^(-theta)/(1-g(theta)). The extra factor3^a_f comes
from the relative guard modulus. Compatibility with the specific
low a_f offset digits is the missing input to a sharper estimate.
