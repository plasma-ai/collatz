---
name: theory/models_computation/pair_trace/L7816_critical_ladder_mass/_proof
desc: "Proof of L7816 at author standing, with the stated hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7816_critical_ladder_mass/_proof

***

A length-\(m\) word with \(o\) odd symbols has weight
\(2^{-m}C(w)=3^o/4^m\). This is its probability under independent
odd/even probabilities \(3/4,1/4\). Under that law,
\[
\Pr(\tau>m)\le\Pr(C_m\le1)\le\mathbb E(C_m^{-1/2})
=\left(\frac{\sqrt6+\sqrt2}{4}\right)^m.
\]
The squared factor is \((2+\sqrt3)/4<1\). First-passage probabilities
therefore sum to one. Exact dynamic counts through 80 symbols check the
decomposition into accumulated hit mass and surviving tilted mass.

This calculation retains no actual source residue or physical interval.
The minus map has the same multiplier kernel but opposite intercepts.
The five map has immediate odd-word weighted mass \(5/4\) and squared
diagonal \(3/2\). No five-map divergence conclusion follows.
