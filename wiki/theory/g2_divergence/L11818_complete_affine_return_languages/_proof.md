---
name: theory/g2_divergence/L11818_complete_affine_return_languages/_proof
title: "Complete affine-return languages give smaller nonjoining H2 outputs \u2014 proof"
desc: "Two explicit complete parity languages recode one unchanged ordinary source into a fixed strictly smaller divergent H2 output with full envelope at most thirty-nine or nine."
tags: []
sources: []
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T15:10:00Z
---

# Complete affine-return languages give smaller nonjoining H2 outputs — proof

***

For a word $w$ of length $L$ with $A$ odd letters, let
$$F_w(x)=\frac{3^A x+C(w)}{2^L}.$$
If an integer start has an integer endpoint under this formal affine word,
every prescribed parity is literal. Otherwise the first failed parity
creates an odd numerator over two; subsequent branches, whose slopes have
odd numerators, preserve an odd numerator over an increasing power of two.
The endpoint would not be integral. For a positive start the resulting
literal orbit remains positive.

Write $h_c(x)=(x-c)/2$. For equal lengths and equal odd counts, the identity
$$F_v(h_c(x))=h_c(F_u(x))$$
is equivalent to
$$2C(v)=C(u)+c(3^A-2^L). \tag{1}$$

## The offset-one language

Put $u=101000000011$, $v=000111010000$. These words have length twelve,
four odd letters and carries $5183,584$. Equation (1) follows from
$2\cdot584-5183=81-4096$. The formal odd branch commutes with $h_1$.
Thus for $R\in\{12,13\}$, the pairs
$$U_R=1^R u,\qquad V_R=1^R v$$
give the same identity with length $R+12$ and odd count $R+4$.
Their multipliers exceed one, with lower bound $3^{16}/2^{24}>1$.
Output odd runs have length at most thirteen, including block boundaries
because each output block ends in zeroes.

## The offset-five language

The simple pair $u=v=110$ has map $(9x+5)/8$ and commutes with $h_5$.
The mixed pair
$$u=11001110110,\qquad v=11101110010$$
has length eleven, seven odd letters and carries $5231,2963$.
Equation (1) is $2\cdot2963-5231=5(2187-2048)$.
The simple and mixed block multipliers are $9/8$ and $2187/2048$.
All input and output blocks end in zero and all output odd runs have
length at most three.

## One actual output for the complete future

Fix one of these languages, with its stated $c$, and let one ordinary
positive $n>c$ have the whole input tape. Set $m=(n-c)/2$. The first
input is odd, so $m$ is integral and $0<m<n$.

At every boundary the input is odd, because the next block begins odd.
Each block multiplier exceeds one and its input carry is positive, so
boundary values grow from $n>c$. Identity (1) gives a positive integral
output endpoint. The literal-word lemma forces the prescribed output
block. Induction uses the same $m$ throughout, and at each boundary $t_j$
gives
$$T^{t_j}(m)=h_c(T^{t_j}(n)). \tag{2}$$
This is the complete unpaused output orbit, not an independently chosen
representative for each finite horizon.

Input boundary values grow geometrically, and (2) gives an unbounded
output subsequence. A deterministic positive integer orbit with an
unbounded subsequence tends to infinity: otherwise a finite set is
visited infinitely often, one state repeats, and the future is bounded
and periodic. Both ordinary orbits therefore diverge.

For positive shortcut Collatz, $d(x)=v_2(x+1)$ is exactly the number of
consecutive odd steps beginning at $x$. Hence the complete output tape
gives $d\le V$ at every clock, where $V=13$ or $3$. Thus $D\le3V$ at
every output clock. A maximizer of $3d(T^h x)-2h$ is itself pd: any
larger future contribution there would contradict maximality at $x$.
Such a maximizer occurs within $\lfloor3V/2\rfloor$ steps, proving
cofinal pd clocks of depth at most $V$. This proves output H2 directly.

[[theory/g2_divergence/L11819_synchronous_half_affine_nonjoining/_index|L11819 applies to (2)]]
and excludes a common future at every clock alignment. The construction
therefore uses the separate smaller-H2-output consumer, not inverse
joining. A globally least divergent H2 original cannot have either
complete language. Grand-orbit minimality alone gives no contradiction
to this different orbit.

## Coverage, finite tests, and controls

No ordinary infinite realizer of either language is asserted. Finite
ordinary fixtures check literal words, strict price and return identities;
they do not establish the complete language premise. In particular the
offset-five two-block fixture with $n=22290340812423163$ has actual output
envelope ten at its final retained return. The infinite-language bound
nine cannot be inferred from that finite prefix.

Formal concatenations of $1110$ and $11110$ are expanding with bounded
odd runs and avoid a tail in either input language. They have no $00$,
whereas every offset-one block and the mixed offset-five block contain it;
the remaining offset-five block $110$ has the wrong recurring odd-run
length. These are formal controls, not ordinary counterexamples.

For signed three the simple word $110$ has fixed point $5$ and commuting
half map $(x+5)/2$, which is not strict at its minimum $5$. The analogous
map at the cycle minimum $17$ returns $17$. For positive five the cycle
center $13$ gives $(x+13)/2$, which costs nine at its grand minimum five.
The positive-five $110$ block instead has fixed point $-7/17$, with
half map $(17x-7)/34$, integral at no integer. The native guards and
prices are retained in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/evidence/_index|finite evidence]].
