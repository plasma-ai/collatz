---
name: theory/models_computation/pair_trace/L6025_prefix_transport_supplier/_refutation
desc: "The source 7911 is tight but its legal terminal head starts at 8449, which has no incoming clock above one."
tags: []
sources: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:50:00Z
---

# theory/models_computation/pair_trace/L6025_prefix_transport_supplier/_refutation

***

Choose `j=1`. Then `u=7911`, `b=8449` and `x=12674`.
The original word `111011101100` has length twelve, odd count
eight and carry 8633. It carries `u` to `x`, and `T(b)=x`.
The original and terminal clocks are `6561/4096` and `3/2`,
so any incoming prefix into `b` must have clock greater than
`2187/2048` to make a strict gain at this endpoint.

Every inverse-even descendant of `7911` is divisible by three
and has no integer odd predecessor. Thus all actual heads into
`7911` are all-even and `kappa(7911)=1`.

To prove `kappa(8449)=1`, first observe that a head with clock
greater than one must start below `8449`, by the affine identity
`8449=k*y+B`, with `B>=0`. The [evidence](evidence/_index.md)
checks every source `2<=m<=8449` through its first value below
itself. Every such descent finishes. The greatest clock among
the reported pre-descent hits on `8449` is one, supplied by
the empty head from `8449`.

A later hit from any `m` factors through its first-drop value
`d<m`. The clock to `d` is strictly below one, again from its
nonnegative-carry affine identity. If the later total clock
exceeded one, the remaining head from `d` would have a still
greater clock, contrary to induction on `m`. The base source
`1` visits only `1,2`. Sources at least `8449` cannot have a
strict gain by the same source inequality. This proves the
all-length upper bound; the empty head proves equality.

It follows that the required incoming clock cannot exist,
although the original source satisfies the hypothesis. This
refutes the stated supplier. The larger finite-source
certificate also shows that this original is tight through
time twelve. At time thirteen it reaches `6337<7911`, where
the empty head gains. Thus the failure concerns a retained
terminal word at a fixed endpoint, not arbitrary endpoint
adaptation or the universal JOIN target.
