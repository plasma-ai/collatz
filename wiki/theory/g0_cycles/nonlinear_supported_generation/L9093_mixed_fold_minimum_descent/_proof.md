---
name: theory/g0_cycles/nonlinear_supported_generation/L9093_mixed_fold_minimum_descent/_proof
desc: "Proof and exact scope of L9093."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9093_mixed_fold_minimum_descent/_proof

***

Use $A_b=(2,b)$, $A_b'=(1,b+1)$ for $b\ge1$, and
$B_b=(3,1,1,2,b)$, $B_b'=(1,1,2,4,b-1)$ for $b\ge2$.
The word maps of $A_b,A_b'$ have carries 7 and 5; those of
$B_b,B_b'$ have carries 665 and 475. Within either pair, the length
and exponent sum agree. Thus $H(x)=5x/7$ conjugates every tile map.
It also conjugates every concatenation, and matches adjacent target
boundaries exactly. The five-letter tile is not a concatenation of
the two-letter tiles.

Each source tile carry is divisible by 7. The tile recurrence shows
that divisibility by 7 propagates from one source boundary to the
next. Write any such boundary as $7z$, with $z$ a positive integer;
the corresponding target boundary is $5z$.

Every target block has integer endpoints. An interior state belongs
to $\mathbb Z[1/2]$ by forward iteration from its starting endpoint
and to $\mathbb Z[1/3]$ by backward iteration from its ending endpoint.
It is therefore an integer. Backward recurrence
$y_j=(2^{a_j}y_{j+1}-1)/3$ shows it is odd, and forward recurrence
shows it is positive. Thus the exponents are exact and the target
is an ordinary positive cycle.

For $A_b$, the two source states before the endpoint are $7z$ and
$(21z+1)/4$. The latter is the smaller. The target contains $5z$, and

$$
\frac{21z+1}{4}-5z=\frac{z+1}{4}>0.
$$

For $B_b$, the source states before the endpoint are

$$
7z,\quad\frac{21z+1}{8},\quad\frac{63z+11}{16},\quad
\frac{189z+49}{32},\quad\frac{567z+179}{128}.
$$

For $z\ge1$, the smallest is $(21z+1)/8$. The target contains,
just before its last row, $(405z+73)/256$, and

$$
\frac{21z+1}{8}-\frac{405z+73}{256}
=\frac{267z-41}{256}>0.
$$

Apply the corresponding comparison to the tile containing the global
source minimum. Some target state is strictly below it. Since a
nontrivial positive unit source has $A/K<2$, the equal-clock target
cannot be a repetition of the fixed cycle 1. Passing to its primitive
cycle preserves the minimum.

The full carry $C$ is divisible by 7, since carries compose as integer
linear combinations of the tile carries. At a tile boundary the
source state is $C/D$. Its divisibility by 7 is exactly
$v_7(C)\ge v_7(D)+1$. If $7\nmid D$, ordinary integrality and
$7\mid C$ imply this condition. Modulo 7, powers of 2 are squares
and 3 is a nonsquare. Hence odd $K$ gives $7\nmid D$. For even $K$,
$3^K\equiv2^{K/2}\pmod7$, so $7\mid D$ exactly when
$A\equiv K/2\pmod3$.

For completeness, this fold raises the maximum. An exact source first
exponent 2 at $7z$ forces $z\equiv7\pmod8$, and a first exponent
3 forces $z\equiv11\pmod{16}$. Inspection of the source expressions
shows that the boundary $7z$ is the largest state of each tile before
its endpoint. At the largest source boundary, an $A$ target has
$(15z+1)/2>7z$, and a $B$ target has $(45z+5)/4>7z$.
Thus minimum descent cannot be reported as maximum descent.

The sign and multiplier matter. At offset $-1$, folding $7\to5\to7$
gives the same M5 cycle with minimum 5. At multiplier 5 the two
carry ratios are $7/9$ and $1311/2313$, not a common $5/7$.
The positive fixed cycle fails the seven gate. Support of every
new intermediate remains a separate requirement for a supported target.
