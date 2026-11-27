---
name: theory/models_computation/cyclic_firings/L5771_primitive_firing_odometer/_proof
desc: Dividing a hypothetical common factor produces a smaller stable upper script, contradicting least action.
tags: []
sources: []
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---
# theory/models_computation/cyclic_firings/L5771_primitive_firing_odometer/_proof

***

Let \(f=c-Lv\) be the stable final state. Suppose \(h\ge2\) divides
every coordinate of the nonzero \(v\). Then \(v/h\) is a nonnegative
integer vector and

\[
 c-L(v/h)=\frac{(h-1)c+f}{h}.
\]

Each coordinate lies in \([0,Q_i)\), because \(c_i\le Q_i\) and
\(f_i<Q_i\). It is an integer, so \(v/h\) is a stable upper script.
The least-action comparison supplied by
[[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_index|L5770]]
gives \(v\le v/h\), impossible for nonzero \(v\).
The zero odometer is explicitly excluded. This is an author-recorded proof.
