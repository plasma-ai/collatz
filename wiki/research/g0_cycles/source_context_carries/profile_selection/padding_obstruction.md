---
name: research/g0_cycles/source_context_carries/profile_selection/padding_obstruction
desc: "All-two padding of two native sources fails at every position and proposed length."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/padding_obstruction

***

[[theory/g0_cycles/L13143_native_two_padding_obstruction/_index|L13143]]
excludes any nonempty exponent-two insertion into either
forcing-14303 source with minimum 386593 or 385057.
Its [[theory/g0_cycles/L13143_native_two_padding_obstruction/_proof|proof]]
combines comparison, an integer run bound, the new conductor and
small ordinary trajectories.

Every source state exceeds $c=14303$. A total of $R$ inserted
twos decreases the multiplier by $(3/4)^R$ and strictly lowers
every retained phase. All target states stay below the source
maximum $M$. An inserted run of length $r$ starting at $z$ has
$$
z_{\rm after}=c+3^r(z-c)/4^r.
$$
An integer completion requires $4^r\mid z-c$. The case $z=c$
forces the all-two base cycle, incompatible with either source.
The maxima 43968211 and 38863411 force each $r\le12$, hence
$1\le R\le204$. This is a bound for every hypothetical integer
completion, not a length cutoff assumed in the theorem.

The prime 14303 divides $5077565$ and
$\operatorname{ord}_{14303}(4/3)=7151$. It is therefore coprime
to $2^{27+2R}-3^{17+R}$ throughout the forced range. Every
integer target state would be divisible by 14303, yielding an
ordinary cycle with an odd state at most 27. All such starts
reach one, while the source letters exclude the all-base word.

A different restricted insertion also fails. Insert one word
$V$ with the same counts as $W$, demanding strict affine
contraction at the splice phase. For $P=2^{27},Q=3^{17}$ and
$N=P+Q=263357891$,
$$
X_i-Y_i=P(\rho_W-\rho_V)/(GN).
$$
Contraction implies $0<\rho_W-\rho_V<GX_i<GN$, since both maxima
are below $N$. Coprimality with $P$ makes integral $Y_i$
impossible. Expanding insertions whose interiors later lower
the minimum are outside this conclusion.

Actual native forcing and integer divisibility are essential.
Neither obstruction excludes ordinary countercycles or the
native repeated returns in
[[theory/g0_cycles/L13144_native_repeated_minima/_index|L13144]].
