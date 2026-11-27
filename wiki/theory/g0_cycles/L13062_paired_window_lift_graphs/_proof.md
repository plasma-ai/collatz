---
name: theory/g0_cycles/L13062_paired_window_lift_graphs/_proof
desc: "Exact image and input cylinders, overlap divisibility, conductor-preserving lifts, and the all-period finite-graph equivalence."
tags: []
sources: []
created: 2026-10-30T12:55:00Z
updated: 2026-10-30T12:55:00Z
---

# theory/g0_cycles/L13062_paired_window_lift_graphs/_proof

This is the author-recorded proof of [L13062](_index.md).

## Native blocks and both cylinders

At a block boundary put $x=18z+1$. Labels $j=0,1,2$ denote
$1^j22$ and give

$$F_j(z)=\frac{q_jz+t_j}{p_j},\qquad
(p_j,q_j,t_j)=(16,9,0),(32,27,1),(64,81,5).$$

For example the odd-row affine numerators of 22,122,1122 are
$9x+7$, $27x+23$, $81x+73$, with denominators 16,32,64.
Substitution gives the displayed block maps. Exact integrality occurs
at $z=0\pmod{16}$, $13\pmod{32}$, $11\pmod{64}$ respectively.
These classes give the exact valuations in the named odd words,
including oddness of the terminal value.

Conversely, every boundary in a paired ordinary cycle follows two
exponent-two rows. Their formula $(9x+7)/16$ is 1 modulo 9 when
integral, and is odd, so it is 1 modulo 18. Thus the block coordinate
covers the entire paired branch. The state $z=0$ is the base $x=1$.

For a word $w$ write $F_w=(Q_wz+\tau_w)/P_w$. Composition gives

$$\tau_{uv}=Q_v\tau_u+P_u\tau_v.$$

The exact integer input cylinder is
$z=-\tau_w Q_w^{-1}\pmod{P_w}$; extending the word specifies the
next dyadic digits since every $Q_w$ is odd. Inverting the composition
shows that its integer image cylinder is
$z=\tau_w P_w^{-1}\pmod{Q_w}$. Exact divisibility gives every
intermediate integer, not only the two endpoints. This also follows
inductively from the composition identity and coprimality of powers
of 2 and 3.

The image classes of single blocks are 0 modulo 9, 11 modulo 27,
and 14 modulo 81. Their least positive inverse inputs are respectively
16,13,11. Therefore every positive integer in an image cylinder has
positive native predecessors throughout that word. Zero has a native
predecessor only through label zero, and follows only label zero.

For a context $(b,f)$ of equal lengths $L$, the past and future
conditions have coprime moduli. CRT therefore specifies one
representative $r\in[0,h)$, $h=P_fQ_b$. Every integer in this class
has both exact windows. Since $p_j\ge16$ and $q_j\ge9$,

$$h\ge144^L.$$

## Overlap and lift dynamics

On a cyclic label word, subscripts denote phases modulo its length.
Let $f_i$ and $b_i$ be the length-$L$ future and past at phase $i$.
For any integer representatives $X_i$ of these classes, put

$$G_i=p_iX_{i+1}-q_iX_i-t_i,
\qquad M_i=P_{f_i}Q_{b_{i+1}}.$$

The values $F_i(X_i)$ and $X_{i+1}$ share a future of length $L-1$.
Multiplying that cylinder congruence by $p_i$ gives
$P_{f_i}\mid G_i$. They also share the last $L$ past blocks, so
$Q_{b_{i+1}}\mid G_i$; multiplication by $p_i$ does not change
this odd divisibility. The moduli are coprime, hence $M_i\mid G_i$.
This statement uses integer windows and does not assert $G_i=0$.

Apply it to the least representatives and write

$$k_i=\frac{p_i r_{i+1}-q_i r_i-t_i}{M_i}\in\mathbb Z.$$

The outer factors of the windows give the exact identities

$$p_i h_{i+1}=M_i p_{i+L},\qquad
q_i h_i=M_i q_{i-L}.$$

Since $0\le r_i/h_i<1$ and $0\le t_i/M_i<1$, they imply

$$-q_{i-L}\le k_i<p_{i+L}.$$

For $X_i=r_i+h_i n_i$, substituting into $G_i=0$ now gives

$$p_{i+L}n_{i+1}=q_{i-L}n_i-k_i.\tag{1}$$

Thus (1) is an exact reformulation of the ordinary recurrence,
including all lift digits. For positive integer roots $n_i\ge0$.
The signs and correlations of $k_i$ remain part of the state.

Over one period the products of the shifted $p$ and $q$ factors
are still $P$ and $Q$. Let $T_L$ be the integer translation in
this composed lift map. Since the context returns to itself,
conjugating by $X_0=r_0+h_0n_0$ gives

$$\tau-(P-Q)r_0=h_0T_L.$$

Put $D=P-Q$. It is nonzero and coprime to 6; $h_0$ is a product
of powers of 2 and 3. Therefore

$$\gcd(D,T_L)=\gcd(D,h_0T_L)=\gcd(D,\tau).$$

In particular the reduced periodic denominator $|D|/\gcd(D,\tau)$
is unchanged. The equation $Dz=\tau$ at denominator one is retained.

## The finite graphs and the whole branch

A vertex of $G_L$ is a word of length $2L$, split into its $L$ past
and $L$ future blocks. Its integer value is the least CRT representative
just defined. A word of length $2L+1$ gives an edge from its first
$2L$ symbols to its last $2L$ symbols. Keep this edge if, for its
central label $j$,

$$p_jr_{\mathrm{next}}=q_jr+t_j.\tag{2}$$

This is exactly the zero-lift part of (1), with $n_i=n_{i+1}=0$.
All its edges are actual integer block steps. The zero representative
occurs only at the all-zero context, by the native zero predecessor
and successor facts above; its loop is the base orbit.

If $G_L$ has any other directed cycle, all its representatives are
positive and (2) gives a positive ordinary closed orbit in the paired
grammar. Repeated states or a nonprimitive graph walk cause no problem:
the resulting ordinary orbit has a primitive nonbase cycle.

Conversely, suppose a nonbase ordinary paired cycle has maximum block
state $Z$. Choose $L$ with $144^L>Z$. Each phase lies in the CRT class
of its actual past and future. Since $0<z_i<h_i$, that integer is
exactly $r_i$. Every edge therefore satisfies (2), giving a nonbase
cycle in $G_L$. This proves the claimed equivalence for all periods.

No height upper bound, irrationality estimate or finite period floor
is used in this equivalence. Its remaining uniform acyclicity assertion
is the paired-cycle problem itself, not a proved consequence of the
finite graph checks.
