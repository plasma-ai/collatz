---
name: theory/g2_divergence/L9390_expanding_pole_grammar/_proof
desc: "Exact binary cylinders, positive parameter growth, complete insertion runs, and one fixed post-seed zero extension."
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L9390_expanding_pole_grammar/_proof

***

**Standing.** Author-recorded proof, tier 0.

Write $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$ for even $x$.
At a pole $P_3(s)$ the shifted pair is $(x+1,y+1)=(27s,7s)$.
For a word $w=e_0\cdots e_{h-1}$, its shifted affine formula is

$$
T^h(x)+1=\frac{3^{a(w)}(x+1)+C(w)}{2^h},\qquad
C_{i+1}=3^{e_i}C_i+(1-e_i)2^i,\quad C_0=0.
$$

The parity word is literal in precisely one residue class of $x$
modulo $2^h$: lift one bit at a time, observing that changing the
initial value by $2^i$ flips the parity at clock $i$ while preserving
all earlier branches. This also proves necessity of the cylinder. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For $U=0101101101100101111$ and $V=0111110110111010100$, the exact
calculations are:

| Pair | Length | Odds in each word | $C(U)$ | $C(V)$ | Parameter residue |
| --- | ---: | ---: | ---: | ---: | ---: |
| $U/V$ | 19 | 12 | 5249853 | 1361073 | 384265 modulo 524288 |
| $1U/1V$ | 20 | 13 | 10499706 | 2722146 | 605702 modulo 1048576 |

The two constants in the first row are $27C$ and $7C$, with
$C=194439$; a common odd step doubles the shifted carry at fixed
total word convention. Thus the displayed returns follow. Independent
binary lifting of both words gives the same parameter residue in each
row. This is stronger than terminal divisibility alone.

Put $j_0=3$, $E_0=0$, and
$E=3^j(y+1)-7(x+1)$. The four branch updates are

$$
\begin{array}{c|c|c}
(e,\delta)&j'&E'\\
(0,0)&j&(E+3^j-7)/2\\
(1,1)&j&3E/2\\
(1,0)&j+1&3(E+3^j)/2\\
(0,1)&j-1&(E-7)/2.
\end{array}
$$

The $U/V$ trace returns to $(3,0)$, has no interior pole, and uses
only levels zero through three. A prepended common odd step remains
at the pole. Every output odd run starting at a source-zero/output-one
insertion ends within $V$, with remaining length at most four.
At a block junction $V$ ends in two zeros; the next block starts in
either a common zero or a common one followed by a common zero.
The largest source or output odd run, including a junction, is five.
These finite calculations are independently replayed by
[the shared exact evidence](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index.md).

Both maps have positive intercept and slope at least
$\lambda_0=531441/524288>1$. If one positive integer parameter
realizes infinitely many blocks, its boundary parameters tend to
infinity. There are only finitely many within-block prefixes; every
one has a fixed positive slope as a function of its starting
parameter. Hence both entire orbits tend to infinity, not just their
boundary subsequences. The run bound gives
$d_x(t),d_y(t)\le5$ and therefore full envelopes
$D_x(t),D_y(t)\le15$, where
$D_x(t)=\max_{u\ge0}(3d_x(t+u)-2u)$.

## One fixed positive payment

Let $W=1110010101000010010$, with a code letter $r$ denoting the
paired block $1^rU/1^rV$. Each prefix with total length $h$ and odd
count $a$ has one compatible initial parameter residue modulo $2^h$.
To append a block of modulus $d$ and required residue $r_w$, let
$r$ be the current least initial residue and let $s_{\rm cur}(r)$
be its returned parameter. The new least residue is

$$
r_{\rm new}=r+2^h b,\qquad
b=(r_w-s_{\rm cur}(r))3^{-a}\pmod d,\quad 0\le b<d.
$$

The inverse exists because $3$ is odd. This computes the least
residue, not a randomly chosen finite lift. For both the 18-block and
19-block prefixes the result is

~~~text
s_0 =
733196304020426254468345594240645858250229212726893422792934768992564723862542123773269444425240555372038.
~~~

The precisions are respectively $350$ and $369$; $s_0$ has 349 bits.
The nineteenth extension digit is zero. Its terminal parameter is

~~~text
s_19 =
24309049663080211598488087854599763207142007202208270857302719764624930417526892672375319567106612087326918.
~~~

Pay $n=8s_0-1$ and $m=7s_0-1$ once. The input's first three
steps are odd and $T^3(n)=27s_0-1$. Thus $0<m<n$ and the
literal block replay keeps the same output. The last block runs at
comparison clocks $350$ through $369$, or original clocks $353$
through $372$. The original $n$ has 352 bits.

The least homogeneous source-prefix multiplier within $U$ is
$6561/32768$. Starting with the common odd step in $W$ pays

$$
\frac{27}{8}\frac32\frac{6561}{32768}
 =\frac{531441}{524288}>1.
$$

All shifted carries are nonnegative. After this first block the
boundary parameter has grown by a factor exceeding $3/2$; all later
boundary parameters increase. The same margin therefore covers every
later block, including those with no common wait. The source stays
above $n$ throughout. The initial three original steps also stay
above $n$.

For $z=7153s_{19}+194439$, the two next centered guards require
$z=0\bmod 2^{19}$ or $z=64813\bmod2^{20}$. The actual residues
are $105453$ and $629741$. Both fail. Complete replay gives first
original descent at clock $408$, next nontrivial pole at comparison
clock $544$, and a repeated joint state beginning at comparison
clock $2238$ with period two and both values in $\{1,2\}$. Its
complete insertion maximum is twelve, not the prefix bound four.

## Scope and controls

This refutes the assertion that every return needs a new nonzero
initial binary digit. It supplies neither eventual stabilization nor
an ordinary infinite path. All words here avoid $000$; their finite
coefficient bank is not a word-complete cover. The constants and guards
use the positive ternary map. Native signed and quinary cycles are
retained by the shared evidence, and no map-uniform descent conclusion
is made.
