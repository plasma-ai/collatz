---
name: theory/g2_divergence/L11821_bounded_half_affine_forbidden_factor/_proof
title: "A forbidden factor for bounded half-affine identity parses \u2014 proof"
desc: "Every finite integer half-affine identity palette with bounded synchronous gaps omits an explicit binary factor, including under the native signed-three and positive-five maps."
tags: []
sources: []
created: "2026-10-29T17:08:00Z"
updated: 2026-12-09T08:21:53Z
---

# A forbidden factor for bounded half-affine identity parses — proof

***

For a binary word $w$ of length $L$ and odd count $A$, write
$$F_w(x)=\frac{q^A x+C_w}{2^L}.$$
The carry is obtained by starting at zero and, at each odd letter in
position $i$ (starting from zero), replacing $C$ by $qC+b2^i$.
An affine identity between the two half maps forces equal odd counts
and is exactly
$$2C_v=C_u+q^A c-2^L c'. \tag{1}$$
The input boundary parity is part of the parse definition. No actual
infinite integer realization is assumed.

We first establish two elementary literal-word facts. A finite prescribed
parity word for an odd $q$ fixes a single residue modulo the appropriate
power of two: extend the word by one letter and exactly one of the two
lifts has that next parity. Thus arbitrarily large positive integers
realize any finite word, including a prescribed parity at its endpoint.
Also, if the formal endpoint of a word at an integer is integral, all
its parities are literal. At the first wrong parity the new value has
odd numerator over two; subsequent branches with odd multiplier retain
odd numerator over a strictly increasing power of two. They cannot
restore integrality. (In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) This argument also applies to negative integers.

Offset zero is absorbing. An edge from $c=0$ starts with an even input.
Choose a positive finite realizer of $u$ with endpoint parity $c'$.
For the signed-three map choose it large enough that its whole finite
segment remains positive. The initial output is $x/2=T(x)$. Equation
(1) and the endpoint parity make its formal output endpoint integral,
so the output word is literal. Its letters are the input shifted once:
delete the initial zero and append the endpoint parity. Equal odd counts
force that appended parity to be zero. The output endpoint is $x'/2$;
the half-affine identity therefore forces $c'=0$. All later parsed
boundaries are even.

An all-zero input block has $A=0$, so its output is also all zero.
Equation (1) then gives $c'=c/2^L$. Set $K=2W+k$. If a run of $K$
zeros occurs, there are parsed boundaries within $W$ clocks of its
two ends. Their separation is at least $k$, and every intervening
block is all zero. The later integral offset has absolute value at
most $R/2^k<1$, so it is zero. Every subsequent boundary is even.
A run of $W$ ones immediately following these zeros would require
a gap of at least $W+1$ between even boundaries. This contradicts
the gap bound and proves the forbidden-factor assertion.

The periodic formal tape $(0^K1^W)^\infty$ contains the forbidden
factor and has no odd run longer than $W$. At each start of its
length-$W$ odd run, the full envelope
$\sup_{h\ge0}(3r_{t+h}-2h)$ is $3W$. These checkpoints are cofinal,
so even coverage of every formal H2 tape fails. This tape is not
asserted to have a positive ordinary realization.

The factor has positive probability in a Bernoulli($p$) tape. Its
occurrences in disjoint windows are independent, so the probability
of avoiding it forever after any fixed clock is zero. A countable
intersection over the clocks, $R$ and $W$ proves the last assertion.
No inference about ordinary integer tapes follows: they form a
countable exceptional set. The argument transports to both native
control maps and cannot be the missing positive-three acquisition step.

The finite evidence independently builds all permitted edges by solving
(1) for $c'$ and checks the asserted factor for $(R,W)=(1,1),(3,4),(7,8)$
under each of the three maps. At $(7,8)$ in positive three it also
checks the shorter forbidden factor `0000111111110101` in the full
1667-edge graph. Its parser permits every possible first boundary
and ignores the preceding partial block; this relaxation makes rejection
conservative, but accepted counts would not be exact two-sided factor
counts. The proof above, not these examples, gives the all-parameter result.
